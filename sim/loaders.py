from math import degrees
from xml.etree import ElementTree as ET

import pyvista as pv


def origin(node):  # 把 URDF 的安装位姿转换为矩阵。
    pose = pv.Transform()  # 未指定安装位姿时使用单位矩阵。
    if node is not None:  # 有 origin 时读取旋转和平移。
        r, p, y = map(float, node.get('rpy', '0 0 0').split())  # 绕 X、Y、Z 的弧度。
        pose.rotate_x(degrees(r)).rotate_y(degrees(p)).rotate_z(degrees(y))  # 先旋转。
        pose.translate(tuple(map(float, node.get('xyz', '0 0 0').split())))  # 再平移。
    return pose.matrix  # 返回局部安装矩阵。



def load_urdf_parts(path):
    """读取 URDF 的零位网格，返回装配好的网格列表。"""
    robot = ET.parse(path).getroot()  # 读取模型结构。
    links = robot.findall("link")
    parents = {}
    for joint in robot.findall("joint"):
        child = joint.find("child").attrib["link"]
        parents[child] = (joint.find("parent").attrib["link"], origin(joint.find("origin")))

    # 不作为任何关节子节点的连杆就是根；不依赖基座名称或 XML 的关节顺序。
    poses = {link.attrib["name"]: pv.Transform().matrix for link in links
             if link.attrib["name"] not in parents}

    def link_pose(name):
        if name not in poses:
            parent, offset = parents[name]
            poses[name] = link_pose(parent) @ offset
        return poses[name]

    parts = []
    for link in links:  # 分别加载各连杆。
        for visual in link.findall("visual"):  # 跳过没有外观的辅助坐标系。
            mesh = pv.read(path.parent / visual.find("geometry/mesh").get("filename"))  # 读取网格。
            mesh.transform(link_pose(link.attrib["name"]) @ origin(visual.find("origin")), inplace=True)  # 装配到零位。
            parts.append(mesh)

    return parts


# TODO: 支持通用 URDF 和独立 STL 导入。
