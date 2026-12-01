# Menyimpan data pengguna yang sedang login selama aplikasi berjalan
class SessionService:
    def __init__(self):
        self.current_user = None

    def login(self, user):
        self.current_user = dict(user)

    def logout(self):
        self.current_user = None

    def is_logged_in(self):
        return self.current_user is not None

    def get_user(self):
        return self.current_user
