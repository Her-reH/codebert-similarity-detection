from PySide6.QtCore import QThread, Signal


# Thread terpisah untuk proses deteksi agar aplikasi tetap responsif
class DetectionWorker(QThread):
    progress = Signal(int, str)
    succeeded = Signal(int)
    failed = Signal(str)

    def __init__(self, service, assignment_id, parent=None):
        super().__init__(parent)
        self.service = service
        self.assignment_id = assignment_id

    def run(self):
        try:
            total = self.service.run(
                self.assignment_id,
                progress=lambda percent, text: self.progress.emit(percent, text),
            )
        except Exception as error:
            self.failed.emit(str(error))
            return
        self.succeeded.emit(total)