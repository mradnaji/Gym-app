import os
import customtkinter as ctk

from services.auth_service import AuthService
from services.database_service import DatabaseService
from ui.login_window import LoginWindow
from ui.main_window import MainWindow


class GymManagementApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.project_root = os.path.abspath(os.path.dirname(__file__))
        self.database_path = os.path.join(self.project_root, "gym.db")

        self.db_service = DatabaseService(self.database_path)
        self.auth_service = AuthService(self.database_path)
        self.db_service.initialize()

        self.current_user = None
        self.session_token = None
        self.main_window = None
        self._is_closing = False

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title("Gym Management System")
        self.geometry("400x300")
        self.withdraw()

        self._create_default_admin()
        self._show_login()

    def _create_default_admin(self):
        """Create a default admin user if none exists."""
        try:
            conn = self.auth_service.database.connect()
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) as count FROM users")
            user_count = cursor.fetchone()["count"]
            self.auth_service.database.close()

            if user_count == 0:
                self.auth_service.create_user(
                    username="admin",
                    password="admin123",
                    email="admin@gym.com",
                    role="admin",
                )
                print("Default admin created: username=admin, password=admin123")
        except Exception as exc:
            print(f"Error creating default admin: {exc}")

    def _show_login(self):
        """Open login and continue only when authentication succeeds."""
        login_window = LoginWindow(self.auth_service)
        login_window.wait_window()

        user_data = login_window.get_user_data()
        if not user_data:
            self.destroy()
            return

        self.current_user = user_data
        self.session_token = login_window.get_session_token()
        self._show_main_window()

    def _show_main_window(self):
        """Show the main dashboard window."""
        self.deiconify()
        self.main_window = MainWindow(
            self.db_service,
            self.current_user,
            self.session_token,
            app_ref=self,
        )
        self.main_window.protocol("WM_DELETE_WINDOW", self._on_closing)
        self.main_window.mainloop()

    def _on_closing(self):
        """Close user session and application cleanly."""
        if self._is_closing:
            return
        self._is_closing = True

        if self.session_token:
            try:
                self.auth_service.logout(self.session_token)
            except Exception:
                pass

        if self.main_window:
            try:
                if self.main_window.winfo_exists():
                    self.main_window.destroy()
            except Exception:
                # Work around sporadic CustomTkinter widget teardown issues.
                pass

        try:
            if self.winfo_exists():
                self.destroy()
        except Exception:
            pass


def main():
    GymManagementApp()


if __name__ == "__main__":
    main()
