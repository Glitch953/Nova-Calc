import tkinter as tk

from engine import Calculator, CalcError

BG = "#1e1f26"
SCREEN = "#14151a"
TEXT = "#f2f2f2"
GREY = "#8b8fa3"
ORANGE = "#ff9f1c"
RED = "#e63946"

COLORS = {
    "num": ("#34495e", "#ffffff"),
    "op": ("#6c3fc5", "#ffe066"),
    "func": ("#1b6b6b", "#e6fffa"),
    "equals": ("#2ecc71", "#0b2a1a"),
    "clear": ("#ff4d6d", "#ffffff"),
}
ACTIVE = "#ffd166"

# (label, row, column, width, style)
BUTTONS = [
    ("MC", 0, 0, 1, "func"), ("MR", 0, 1, 1, "func"), ("M+", 0, 2, 1, "func"),
    ("M-", 0, 3, 1, "func"), ("DEG", 0, 4, 1, "func"), ("⌫", 0, 5, 1, "op"),
    ("sin", 1, 0, 1, "func"), ("cos", 1, 1, 1, "func"), ("tan", 1, 2, 1, "func"),
    ("ln", 1, 3, 1, "func"), ("log", 1, 4, 1, "func"), ("√", 1, 5, 1, "func"),
    ("x²", 2, 0, 1, "func"), ("xʸ", 2, 1, 1, "func"), ("n!", 2, 2, 1, "func"),
    ("π", 2, 3, 1, "func"), ("e", 2, 4, 1, "func"), ("Ans", 2, 5, 1, "func"),
    ("7", 3, 0, 1, "num"), ("8", 3, 1, 1, "num"), ("9", 3, 2, 1, "num"),
    ("÷", 3, 3, 1, "op"), ("(", 3, 4, 1, "op"), (")", 3, 5, 1, "op"),
    ("4", 4, 0, 1, "num"), ("5", 4, 1, 1, "num"), ("6", 4, 2, 1, "num"),
    ("×", 4, 3, 1, "op"), ("%", 4, 4, 1, "op"), ("C", 4, 5, 1, "clear"),
    ("1", 5, 0, 1, "num"), ("2", 5, 1, 1, "num"), ("3", 5, 2, 1, "num"),
    ("−", 5, 3, 1, "op"), ("+", 5, 4, 1, "op"), ("±", 5, 5, 1, "op"),
    ("0", 6, 0, 2, "num"), (".", 6, 2, 1, "num"), ("=", 6, 3, 3, "equals"),
]

# what gets typed when a button is pressed
TYPED = {
    "sin": "sin(", "cos": "cos(", "tan": "tan(", "ln": "ln(", "log": "log(",
    "√": "sqrt(", "x²": "^2", "xʸ": "^", "n!": "!", "Ans": "ans",
}


class App:
    def __init__(self, root):
        self.root = root
        self.calc = Calculator()

        root.title("Nova Calc")
        root.configure(bg=BG)
        root.resizable(False, False)

        left = tk.Frame(root, bg=BG)
        left.grid(row=0, column=0, padx=(12, 6), pady=12)
        right = tk.Frame(root, bg=BG)
        right.grid(row=0, column=1, padx=(6, 12), pady=12, sticky="ns")

        self.make_screen(left)
        self.make_buttons(left)
        self.make_history(right)

        root.bind("<Return>", lambda e: self.equals())
        root.bind("<KP_Enter>", lambda e: self.equals())
        root.bind("<Escape>", lambda e: self.clear())
        self.entry.focus_set()

    def make_screen(self, parent):
        box = tk.Frame(parent, bg=SCREEN)
        box.grid(row=0, column=0, sticky="ew", pady=(0, 10))

        self.last_expr = tk.Label(box, anchor="e", bg=SCREEN, fg=GREY,
                                  font=("Segoe UI", 11))
        self.last_expr.pack(fill="x", padx=10, pady=(8, 0))

        self.text = tk.StringVar()
        self.entry = tk.Entry(box, textvariable=self.text, justify="right",
                              bg=SCREEN, fg=TEXT, insertbackground=ORANGE,
                              relief="flat", width=16,
                              font=("Segoe UI", 26, "bold"))
        self.entry.pack(fill="x", padx=10, pady=(0, 4))

        self.status = tk.Label(box, text="DEG", anchor="w", bg=SCREEN,
                               fg=GREY, font=("Segoe UI", 9))
        self.status.pack(fill="x", padx=10, pady=(0, 6))

    def make_buttons(self, parent):
        grid = tk.Frame(parent, bg=BG)
        grid.grid(row=1, column=0)

        for label, row, col, width, style in BUTTONS:
            bg, fg = COLORS[style]
            btn = tk.Button(grid, text=label, bg=bg, fg=fg, bd=0,
                            relief="flat", activebackground=ACTIVE,
                            font=("Segoe UI", 12, "bold"),
                            command=lambda l=label: self.press(l))
            btn.grid(row=row, column=col, columnspan=width, sticky="nsew",
                     padx=3, pady=3, ipadx=6, ipady=8)
            if label == "DEG":
                self.deg_button = btn

    def make_history(self, parent):
        tk.Label(parent, text="History", bg=BG, fg=GREY,
                 font=("Segoe UI", 10, "bold")).pack(anchor="w")

        self.history_box = tk.Listbox(parent, width=24, height=18, bg=SCREEN,
                                      fg=TEXT, relief="flat",
                                      highlightthickness=0,
                                      selectbackground="#3d4155",
                                      font=("Consolas", 10))
        self.history_box.pack(fill="y", expand=True, pady=(4, 6))
        self.history_box.bind("<Double-Button-1>", self.reuse_history)

        tk.Button(parent, text="Clear history", bg="#3d4155", fg=TEXT,
                  relief="flat", command=self.clear_history).pack(fill="x")

    # ---- button logic ----

    def type_text(self, s):
        self.entry.insert(tk.INSERT, s)
        self.entry.focus_set()

    def press(self, label):
        if label == "=":
            self.equals()
        elif label == "C":
            self.clear()
        elif label == "⌫":
            pos = self.entry.index(tk.INSERT)
            if pos > 0:
                self.entry.delete(pos - 1)
        elif label == "±":
            s = self.text.get()
            self.text.set(s[1:] if s.startswith("-") else "-" + s)
        elif label == "DEG":
            self.calc.degrees = not self.calc.degrees
            self.deg_button.config(text=self.mode())
            self.update_status()
        elif label in ("MC", "MR", "M+", "M-"):
            self.memory_button(label)
        else:
            self.type_text(TYPED.get(label, label))

    def mode(self):
        return "DEG" if self.calc.degrees else "RAD"

    def update_status(self):
        msg = self.mode()
        if self.calc.memory:
            msg += "    M = " + self.calc.show(self.calc.memory)
        self.status.config(text=msg, fg=GREY)

    def memory_button(self, label):
        if label == "MC":
            self.calc.mem_clear()
        elif label == "MR":
            self.type_text(self.calc.show(self.calc.memory))
        else:
            try:
                value = self.calc.calculate(self.text.get())
            except CalcError as err:
                self.status.config(text=str(err), fg=RED)
                return
            if label == "M+":
                self.calc.mem_add(value)
            else:
                self.calc.mem_sub(value)
            self.refresh_history()
        self.update_status()

    def equals(self):
        expr = self.text.get()
        try:
            result = self.calc.calculate(expr)
        except CalcError as err:
            self.status.config(text=str(err), fg=RED)
            return

        self.last_expr.config(text=expr + " =")
        self.text.set(self.calc.show(result))
        self.entry.icursor(tk.END)
        self.update_status()
        self.refresh_history()

    def clear(self):
        self.text.set("")
        self.last_expr.config(text="")
        self.update_status()

    # ---- history ----

    def refresh_history(self):
        self.history_box.delete(0, tk.END)
        for expr, result in reversed(self.calc.history[-100:]):
            self.history_box.insert(tk.END, expr + " = " + result)

    def reuse_history(self, event):
        picked = self.history_box.curselection()
        if picked:
            line = self.history_box.get(picked[0])
            self.text.set(line.rsplit(" = ", 1)[0])

    def clear_history(self):
        self.calc.history.clear()
        self.history_box.delete(0, tk.END)


def run():
    root = tk.Tk()
    App(root)
    root.mainloop()
