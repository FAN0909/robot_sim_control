import os
import re
from math import degrees
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET

import pyvista as pv


# 保存在网格元数据中，不改变加载接口的返回类型。
URDF_RGBA = "urdf_rgba"


def _material_rgba(material):
    color = material.find("color")
    if color is None:
        return None
    rgba = tuple(map(float, color.attrib["rgba"].split()))
    if len(rgba) != 4 or not all(0 <= value <= 1 for value in rgba):
        raise ValueError(f"材质 RGBA 应为 4 个 0 到 1 之间的数：{rgba}")
    return rgba


def _vector3(text):
    # 部分 ROS 模型在位姿中使用 $(optenv 变量 默认值)。
    option = re.fullmatch(r"\$\(optenv\s+(\w+)\s+([^()]*)\)", text.strip())
    if option:
        text = os.environ.get(option[1], option[2])
    x, y, z = map(float, text.split())
    return x, y, z


def _mesh_path(filename, directory, package_dirs):
    """解析本地路径和 ROS 资源 URI，不下载外部资源。"""
    if "://" not in filename:
        candidates = [directory / filename]
    else:
        uri = urlsplit(filename)
        if uri.scheme == "file" and uri.netloc in ("", "localhost"):
            candidates = [Path(unquote(uri.path))]
        elif uri.scheme == "package" and uri.netloc:
            name = uri.netloc
            relative = unquote(uri.path.lstrip("/"))
            if name in package_dirs:
                roots = [Path(package_dirs[name])]
            else:
                roots = []
                for parent in (directory, *directory.parents):
                    manifest = parent / "package.xml"
                    if manifest.is_file() and ET.parse(manifest).findtext("name", "").strip() == name:
                        roots.append(parent)
                        break
                    if parent.name == name:
                        roots.append(parent)
                for entry in os.environ.get("AMENT_PREFIX_PATH", "").split(os.pathsep):
                    if entry:
                        roots.append(Path(entry) / "share" / name)
                for entry in os.environ.get("ROS_PACKAGE_PATH", "").split(os.pathsep):
                    if entry:
                        base = Path(entry)
                        roots.append(base if base.name == name else base / name)
            candidates = [root / relative for root in roots]
        else:
            raise ValueError(f"不支持的网格 URI：{filename}")
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(f"找不到网格 {filename}（模型目录：{directory}）。请检查资源文件和 ROS 包路径。")


def _visual_mesh(visual, directory, package_dirs):
    geometry = visual.find("geometry")
    if geometry is None or not len(geometry):
        raise ValueError("visual 缺少 geometry 几何体")
    shape = geometry[0]
    if shape.tag == "mesh":
        resource = _mesh_path(shape.attrib["filename"], directory, package_dirs)
        try:
            mesh = pv.read(resource)
        except (ValueError, OSError, ImportError) as exc:
            raise ValueError(f"无法读取网格 {resource}：{exc}") from exc
        if isinstance(mesh, pv.MultiBlock):
            mesh = mesh.combine()
        if "scale" in shape.attrib:
            mesh.scale(_vector3(shape.attrib["scale"]), inplace=True)
        return mesh
    if shape.tag == "box":
        x, y, z = _vector3(shape.attrib["size"])
        return pv.Cube(x_length=x, y_length=y, z_length=z)
    if shape.tag == "sphere":
        return pv.Sphere(radius=float(shape.attrib["radius"]))
    if shape.tag == "capsule":
        return pv.Capsule(direction=(0, 0, 1), radius=float(shape.attrib["radius"]),
                          cylinder_length=float(shape.attrib["length"]))
    if shape.tag == "cylinder":
        return pv.Cylinder(direction=(0, 0, 1), radius=float(shape.attrib["radius"]),
                           height=float(shape.attrib["length"]))
    raise ValueError(f"不支持的 URDF 几何体：{shape.tag}")


def origin(node):  # 把 URDF 的安装位姿转换为矩阵。
    pose = pv.Transform()  # 未指定安装位姿时使用单位矩阵。
    if node is not None:  # 有 origin 时读取旋转和平移。
        r, p, y = _vector3(node.get('rpy', '0 0 0'))  # 绕 X、Y、Z 的弧度。
        pose.rotate_x(degrees(r)).rotate_y(degrees(p)).rotate_z(degrees(y))  # 先旋转。
        pose.translate(_vector3(node.get('xyz', '0 0 0')))  # 再平移。
    return pose.matrix  # 返回局部安装矩阵。


def _zero_link_poses(robot, links):
    """从唯一根连杆遍历关节树，得到各连杆在机器人坐标系中的零位姿态。"""
    children = {link.attrib["name"]: [] for link in links}
    if len(children) != len(links):
        raise ValueError("URDF 中存在重名连杆")
    has_parent = set()
    for joint in robot.findall("joint"):
        parent = joint.find("parent")
        child = joint.find("child")
        if parent is None or child is None:
            raise ValueError(f"关节 {joint.get('name')} 缺少 parent 或 child")
        parent, child = parent.get("link"), child.get("link")
        if parent not in children or child not in children:
            raise ValueError(f"关节引用了未定义的连杆：{parent} → {child}")
        if child in has_parent:
            raise ValueError(f"连杆 {child} 被多个关节用作子连杆")
        children[parent].append((child, origin(joint.find("origin"))))
        has_parent.add(child)

    roots = children.keys() - has_parent
    if len(roots) != 1:
        raise ValueError("URDF 关节树应有且仅有一个根连杆")
    root = roots.pop()
    poses = {root: pv.Transform().matrix}
    pending = [root]
    while pending:
        parent = pending.pop()
        for child, offset in children[parent]:
            poses[child] = poses[parent] @ offset
            pending.append(child)
    if len(poses) != len(children):
        raise ValueError("URDF 存在与根连杆不连通的关节环")
    return poses


def load_urdf(path, *, package_dirs=None):
    """加载机器人 URDF，返回机器人坐标系下的零位 visual 网格（含已定义的 RGBA）。

    path 可为字符串或 Path；package_dirs 可选，用于指定 ROS 包名到目录的映射。
    本接口加载可视模型，不创建物理仿真实例。
    """
    path = Path(path).resolve()
    package_dirs = package_dirs or {}
    robot = ET.parse(path).getroot()  # 读取模型结构。
    if robot.tag != "robot":
        raise ValueError("URDF 的根元素应为 <robot>")
    links = robot.findall("link")
    # 允许 visual 引用顶层材质，也允许复用其他 visual 内定义的命名材质。
    palette = {}
    for material in robot.findall("material") + robot.findall("link/visual/material"):
        rgba = _material_rgba(material)
        if material.get("name") and rgba is not None:
            palette.setdefault(material.get("name"), rgba)

    poses = _zero_link_poses(robot, links)
    parts = []
    for link in links:  # 分别加载各连杆。
        for visual in link.findall("visual"):  # 跳过没有外观的辅助坐标系。
            mesh = _visual_mesh(visual, path.parent, package_dirs)
            mesh.transform(poses[link.attrib["name"]] @ origin(visual.find("origin")), inplace=True)  # 装配到零位。
            material = visual.find("material")
            if material is not None:
                rgba = _material_rgba(material) or palette.get(material.get("name"))
                if rgba is not None:
                    mesh.field_data[URDF_RGBA] = rgba
            parts.append(mesh)

    return parts
