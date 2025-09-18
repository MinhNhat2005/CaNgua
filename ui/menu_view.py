# ui/menu_view.py
import tkinter as tk

class MenuView(tk.Frame):
    def __init__(self, master, start_callback, rules_callback, quit_callback):
        super().__init__(master, bg="white")
        tk.Label(self, text="🐴 Game Cá Ngựa", font=("Arial", 28, "bold"), pady=20, bg="white").pack()

        tk.Button(self, text="Chơi mới", font=("Arial", 16), width=20, command=start_callback).pack(pady=10)
        tk.Button(self, text="Luật chơi", font=("Arial", 16), width=20, command=rules_callback).pack(pady=10)
        tk.Button(self, text="Thoát", font=("Arial", 16), width=20, command=quit_callback).pack(pady=10)
