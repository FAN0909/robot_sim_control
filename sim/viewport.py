from PySide6.QtWidgets import QVBoxLayout
from pyvistaqt import QtInteractor
from sim.floor import GridFloor


class RobotViewport:
    """在 Qt 控件中显示机器人模型。"""

    def __init__(self, container):
        self.plotter = QtInteractor(container)
        self.plotter.set_background("#19283c", top="#203149")
        self.floor = GridFloor(self.plotter.renderer)
        self.plotter.camera_position = [(2, -2, 1.6), (0, 0, 0), (0, 0, 1)]
        self.plotter.camera.clipping_range = (0.01, 200)
        layout = QVBoxLayout(container)
        layout.addWidget(self.plotter)

    def show_parts(self, parts):
        for mesh in parts:
            self.plotter.add_mesh(mesh, color="whitesmoke")
        self.plotter.view_isometric()
