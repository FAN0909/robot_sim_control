from pathlib import Path

from PySide6.QtWidgets import QMainWindow

from sim.loaders import load_panda_parts
from sim.viewport import RobotViewport
from ui.ui_main_window import Ui_MainWindow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.viewport = RobotViewport(self.ui.widget_sim)  # 复用 Designer 的容器。
        path = Path(__file__).resolve().parent / "model/franka_panda/panda.urdf"
        parts = load_panda_parts(path)
        self.viewport.show_parts(parts)
