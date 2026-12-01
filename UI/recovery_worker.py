import traceback

from PySide6.QtCore import QThread, Signal


# Menjalankan tugas berat di thread terpisah agar tampilan tidak membeku
class TaskWorker(QThread):
    succeeded = Signal(object)
    failed = Signal(str)

    def __init__(self, task, parent=None):
        super().__init__(parent)
        self.task = task

    # Hasil dikirim lewat sinyal: succeeded bila berhasil, failed bila error
    def run(self):
        try:
            result = self.task()
        except Exception as error:
            traceback.print_exc()
            self.failed.emit(str(error))
            return
        self.succeeded.emit(result)
