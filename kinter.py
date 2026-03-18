import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import re
class PasswordApp:
    def __init__(self, root):
        self.root = root
        self.root.title("SecurePass")
        self.root.geometry("400x550")
        self.root.configure(bg="#121212")
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure("TFrame", background="#121212")
        self.style.configure("TLabel", background="#121212", foreground="#87CEEB", font=("Segoe UI", 10))
        self.style.configure("TCheckbutton", background="#121212", foreground="white")
        self.style.configure("TButton", background="#87CEEB", font=("Segoe UI", 10, "bold"))
        self.main_frame = ttk.Frame(root, padding="20")
        self.main_frame.pack(fill="both", expand=True)
        ttk.Label(self.main_frame, text="Password Generator", font=("Segoe UI", 14, "bold")).pack(pady=10)
        self.len_var = tk.IntVar(value=12)
        ttk.Label(self.main_frame, text="Length:").pack()
        tk.Scale(self.main_frame, from_=8, to=32, variable=self.len_var, orient="horizontal", bg="#121212", fg="#87CEEB", highlightthickness=0).pack(fill="x")
        self.up_var = tk.BooleanVar(value=True)
        self.low_var = tk.BooleanVar(value=True)
        self.dig_var = tk.BooleanVar(value=True)
        self.sym_var = tk.BooleanVar(value=True)
        for text, var in [("Uppercase", self.up_var), ("Lowercase", self.low_var), ("Digits", self.dig_var), ("Symbols", self.sym_var)]:
            ttk.Checkbutton(self.main_frame, text=text, variable=var).pack(anchor="w")
        ttk.Button(self.main_frame, text="Generate", command=self.generate).pack(pady=10)
        self.result_entry = tk.Entry(self.main_frame, font=("Consolas", 12), justify="center", bg="#1e1e1e", fg="#87CEEB", insertbackground="white", bd=0)
        self.result_entry.pack(fill="x", pady=5)
        ttk.Button(self.main_frame, text="Copy to Clipboard", command=self.copy_pwd).pack(pady=5)
        ttk.Separator(self.main_frame, orient="horizontal").pack(fill="x", pady=20)
        ttk.Label(self.main_frame, text="Strength Checker", font=("Segoe UI", 12, "bold")).pack()
        self.check_entry = tk.Entry(self.main_frame, font=("Segoe UI", 10), show="*", bg="#1e1e1e", fg="white", insertbackground="white", bd=0)
        self.check_entry.pack(fill="x", pady=5)
        self.check_entry.bind("<KeyRelease>", self.check_strength)
        self.strength_label = tk.Label(self.main_frame, text="Enter password...", bg="#121212", fg="gray")
        self.strength_label.pack()
    def generate(self):
        chars = ""
        if self.up_var.get(): chars += string.ascii_uppercase
        if self.low_var.get(): chars += string.ascii_lowercase
        if self.dig_var.get(): chars += string.digits
        if self.sym_var.get(): chars += string.punctuation
        if not chars: return
        pwd = "".join(random.choice(chars) for _ in range(self.len_var.get()))
        self.result_entry.delete(0, tk.END)
        self.result_entry.insert(0, pwd)
    def copy_pwd(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.result_entry.get())
    def check_strength(self, event):
        pwd = self.check_entry.get()
        if not pwd:
            self.strength_label.config(text="Enter password...", fg="gray")
            return
        score = sum([len(pwd) >= 8, bool(re.search(r"[A-Z]", pwd)), bool(re.search(r"[a-z]", pwd)), bool(re.search(r"\d", pwd)), bool(re.search(r"\W", pwd))])
        if score <= 2: self.strength_label.config(text="Weak", fg="#FF4B4B")
        elif score <= 4: self.strength_label.config(text="Moderate", fg="#FFA500")
        else: self.strength_label.config(text="Strong", fg="#00FF00")
if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordApp(root)
    root.mainloop()