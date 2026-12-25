# 机器人模型

来源：PyBullet 3.2.7 的 `pybullet_data`（https://pypi.org/project/pybullet/3.2.7/）。A1 许可证另取自 Bullet 仓库 `examples/pybullet/gym/pybullet_data/a1/LICENSE`。使用或分发时请查看各模型的许可声明。

| 模型 | URDF 入口 |
| --- | --- |
| KUKA iiwa 七轴机械臂 | `kuka_iiwa/model.urdf` |
| Franka Panda 机械臂及夹爪 | `franka_panda/panda.urdf` |
| Unitree A1 四足机器人 | `a1/a1.urdf` |
| Clearpath Husky 四轮底盘 | `husky/husky.urdf` |
| Racecar 转向小车 | `racecar/racecar.urdf` |

网格路径相对于各自 URDF 所在目录解析。Panda 已将 `package://meshes/` 改为 `meshes/`，移除碰撞 OBJ 中无对应文件的材质引用，并修正 link6 的贴图路径。Racecar 的 Gazebo ROS 插件需在对应仿真环境另行安装，单纯显示网格不需要这些插件。
