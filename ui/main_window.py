import tkinter as tk
from ui.menu_view import MenuView

class MainWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Game Cá Ngựa 🐴")
        self.root.geometry("800x600")
        self.root.resizable(False, False)

        # Giao diện đầu tiên là menu
        self.menu_view = MenuView(self.root, self.start_game, self.show_rules, self.quit_game)
        self.menu_view.pack(fill="both", expand=True)

    def start_game(self):
        print("👉 Bắt đầu game (sẽ gọi board_view sau này)")

    def show_rules(self):
        rules = """
        🐴 Luật chơi Cá Ngựa:
        - Mỗi người có 4 quân cờ, phải đổ xúc xắc ra số 6 mới được ra chuồng.
        - Quân cờ di chuyển theo vòng bàn cờ và phải về đúng chuồng nhà mình.
        - Ai đưa đủ 4 quân về chuồng trước là thắng.
        """
        rules_window = tk.Toplevel(self.root)
        rules_window.title("Luật chơi")
        tk.Label(rules_window, text=rules, justify="left", padx=10, pady=10).pack()

    def quit_game(self):
        self.root.quit()

    def run(self):
        self.root.mainloop()
