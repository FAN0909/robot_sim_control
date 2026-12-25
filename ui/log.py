from datetime import datetime

from PySide6.QtCore import QObject, Signal
from PySide6.QtWidgets import QPlainTextEdit


class Log(QObject):
    """向日志文本框追加纯文本；从其他线程调用时由 Qt 投递到界面线程。"""

    _line = Signal(str)

    def __init__(self, output: QPlainTextEdit):
        super().__init__(output)
        output.setMaximumBlockCount(1000)
        self._line.connect(output.appendPlainText)

    def _write(self, level: str, message: str) -> None:
        timestamp = datetime.now().strftime('%H:%M:%S')
        self._line.emit(f'[{timestamp}] {level}  {message}')

    def info(self, message: str) -> None:
        self._write('INFO', message)

    def warning(self, message: str) -> None:
        self._write('WARNING', message)

    def error(self, message: str) -> None:
        self._write('ERROR', message)
