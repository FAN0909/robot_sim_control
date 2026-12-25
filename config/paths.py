"""应用内置资源的路径，不依赖启动时的工作目录。"""
from pathlib import Path

# res根目录
RES_DIR = Path(__file__).resolve().parent.parent / "res"

# 模型目录
MODEL_DIR = RES_DIR / "model"

# 主题样式表
THEME_QSS = RES_DIR / "style" / "theme.qss"

#默认 URDF 模型路径
DEFAULT_URDF = MODEL_DIR / "kuka_iiwa" / "model.urdf"
