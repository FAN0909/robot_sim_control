from pathlib import Path

from PySide6.QtWidgets import QFileDialog, QMainWindow, QMessageBox

from config import paths
from sim.viewport import RobotViewport
from ui.log import Log
from ui.ui_main_window import Ui_MainWindow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.log = Log(self.ui.logOutput)

        #初始化UI
        self.init_ui()
        
        #默认加载机器人模型
        self.default_load_robot()


#region =====================================UI==========================================
    def init_ui(self):
        self.load_style_sheet()
        self.viewport = RobotViewport(self.ui.widget_sim)  # 复用 Designer 的容器。

        self.ui.listWidget.setCurrentRow(0)  # 默认选中仿真.
        #信号和槽函数
        self.ui.listWidget.currentTextChanged.connect(self.switch_page)
        self.ui.pushButton_load_urdf.clicked.connect(self.load_urdf)

        #点动
        self.ui.joint1Plus.pressed.connect(self.joint1_Plus_pressed)
        self.ui.joint1Plus.released.connect(self.joint1_Plus_released)
        self.ui.joint1Minus.pressed.connect(self.joint1_Minus_pressed)
        self.ui.joint1Minus.released.connect(self.joint1_Minus_released)


    def load_style_sheet(self):
        """加载 Qt 样式表。"""
        self.setStyleSheet(paths.THEME_QSS.read_text(encoding="utf-8"))

    def default_load_robot(self):
        self._show_urdf(paths.DEFAULT_URDF)

    def switch_page(self, text):
        if text == "仿真":
            self.ui.stackedWidget.setCurrentWidget(self.ui.page_sim)
        elif text == "其他":
            self.ui.stackedWidget.setCurrentWidget(self.ui.page_other)

    def load_urdf(self):
        filename, _ = QFileDialog.getOpenFileName(
            self, "选择 URDF 文件", str(paths.MODEL_DIR), "URDF 文件 (*.urdf *.URDF)"
        )
        if not filename:
            return

        path = Path(filename)
        if path.suffix.lower() != ".urdf":
            self.log.warning(f"不支持的文件类型：{path}")
            QMessageBox.warning(self, "文件类型不支持", "请选择 .urdf 文件。")
            return

        self._show_urdf(path)

    def _show_urdf(self, path: Path):
        try:
            self.viewport.show_parts(path)
        except Exception as exc:
            self.log.error(f"URDF 加载失败：{path} — {exc}")
            QMessageBox.warning(self, "URDF 加载失败", f"{path}\n{exc}")
            return
        self.ui.lineEdit_urdf_path.setText(str(path))
        self.log.info(f"已加载 URDF：{path}")


#endregion =====================================UI==========================================

#region =====================================点动控制==========================================

    def joint1_Plus_pressed(self):
        self.log.info("Jog1+ 按下")
        # 在这里添加点动控制的逻辑

    def joint1_Plus_released(self):
        self.log.info("Jog1+ 松开")
        # 在这里添加点动控制的逻辑

    def joint1_Minus_pressed(self):
        self.log.info("Jog1- 按下")
        # 在这里添加点动控制的逻辑

    def joint1_Minus_released(self):
        self.log.info("Jog1- 松开")
        # 在这里添加点动控制的逻辑



#endregion =====================================点动控制==========================================





