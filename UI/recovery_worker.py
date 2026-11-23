import traceback

from PySide6.QtCore import QThread, Signal


class TaskWorker(QThread):
    succeeded = Signal(object)
    failed = Signal(str)

    def __init__(self, task, parent=None):
        super().__init__(parent)
        self.task = task

    def run(self):
        try:
            result = self.task()
        except Exception as error:
            traceback.print_exc()
            self.failed.emit(str(error))
            return
        self.succeeded.emit(result)
