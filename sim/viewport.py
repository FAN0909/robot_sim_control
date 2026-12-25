from PySide6.QtWidgets import QVBoxLayout
from pyvistaqt import QtInteractor
import pyvista as pv
from vtkmodules.vtkRenderingCore import vtkActor, vtkPolyDataMapper, vtkRenderer

from sim.floor import GridFloor


class RobotViewport:
    """在 Qt 控件中显示机器人模型。"""

    def __init__(self, container):
        self.plotter = QtInteractor(container)
        self.plotter.set_background("#19283c", top="#203149")
        self._base_overlay = None
        self.floor = GridFloor(self.plotter.renderer)
        self.plotter.camera_position = [(2, -2, 1.6), (0, 0, 0), (0, 0, 1)]
        self.plotter.camera.clipping_range = (0.01, 200)
        layout = QVBoxLayout(container)
        layout.addWidget(self.plotter)

    def show_parts(self, parts):
        for mesh in parts:
            self.plotter.add_mesh(mesh, color="whitesmoke")
        if parts:
            self._show_base_frame()
        self.plotter.view_isometric()

    def _show_base_frame(self):
        if self._base_overlay is not None:
            return

        # 单独绘制坐标线，不复用模型的深度缓冲，否则 Z 轴会被底座遮住。
        window = self.plotter.render_window
        overlay = vtkRenderer()
        layer = window.GetNumberOfLayers()
        window.SetNumberOfLayers(layer + 1)
        overlay.SetLayer(layer)
        overlay.InteractiveOff()
        overlay.SetActiveCamera(self.plotter.renderer.GetActiveCamera())
        window.AddRenderer(overlay)
        self._base_overlay = overlay

        # 共用 panda_link0 原点；四条短斜线构成从各角度都可辨认的开放箭头。
        length = 0.40  # 米
        for axis, color in enumerate(("#ff5058", "#42ee81", "#379bff")):
            tip = [0.0, 0.0, 0.0]
            tip[axis] = length
            points = [[0.0, 0.0, 0.0], tip]
            lines = [2, 0, 1]
            for side in ((axis + 1) % 3, (axis + 2) % 3):
                for sign in (-1, 1):
                    wing = tip.copy()
                    wing[axis] -= length * 0.20
                    wing[side] = sign * length * 0.065
                    lines.extend((2, 1, len(points)))
                    points.append(wing)
            mapper = vtkPolyDataMapper()
            mapper.SetInputData(pv.PolyData(points, lines=lines))
            actor = vtkActor()
            actor.SetMapper(mapper)
            actor.GetProperty().SetColor(pv.Color(color).float_rgb)
            actor.GetProperty().SetLineWidth(2)
            actor.GetProperty().LightingOff()
            actor.PickableOff()
            actor.UseBoundsOff()
            overlay.AddActor(actor)
