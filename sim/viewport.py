from PySide6.QtWidgets import QVBoxLayout
from pyvistaqt import QtInteractor


class RobotViewport:
    """在 Qt 控件中显示机器人模型。"""

    def __init__(self, container):
        self.plotter = QtInteractor(container)
        self.plotter.set_background("#A6CFE7", top="#EAF6FC")
        layout = QVBoxLayout(container)
        layout.addWidget(self.plotter)

    def show_parts(self, parts):
        for mesh in parts:
            self.plotter.add_mesh(mesh, color="whitesmoke")
        self.plotter.view_isometric()
