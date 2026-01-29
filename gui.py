import tkinter as tk
from tkinter import messagebox
import datetime

from git_engine import GitArtEngine
from date_mapper import week_day_to_date

CELL_SIZE = 12
CELL_GAP = 3
WEEKS = 53
DAYS = 7

LEFT_PADDING = 50
TOP_PADDING = 70

BG_COLOR = "#f6f8fa"
COLORS = {
    0: "#ebedf0",
    1: "#9be9a8",
    2: "#40c463",
    3: "#30a14e",
    4: "#216e39",
}

DAY_LABELS = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
MONTH_NAMES = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


class GitArtEditor(tk.Tk):
    def __init__(self, repo_path: str):
        super().__init__()

        self.title("Git Art")
        self.configure(bg=BG_COLOR)

        self.repo_path = repo_path
        self.year = tk.IntVar(value=datetime.date.today().year)

        self.grid_data = [
            [0 for _ in range(DAYS)]
            for _ in range(WEEKS)
        ]

        self.build_header()
        self.build_canvas()
        self.recalculate_year()
        self.draw()

    def build_header(self):
        frame = tk.Frame(self, bg=BG_COLOR)
        frame.pack(pady=6)

        tk.Label(frame, text="Year:", bg=BG_COLOR).pack(side="left")
        spin = tk.Spinbox(
            frame,
            from_=2008,
            to=2050,
            width=6,
            textvariable=self.year,
            command=self.on_year_change
        )
        spin.pack(side="left", padx=6)

        tk.Button(
            frame,
            text="Push to Repo",
            command=self.push_to_repo
        ).pack(side="left", padx=12)

    def build_canvas(self):
        width = LEFT_PADDING + WEEKS * (CELL_SIZE + CELL_GAP)
        height = TOP_PADDING + DAYS * (CELL_SIZE + CELL_GAP)

        self.canvas = tk.Canvas(
            self,
            width=width,
            height=height,
            bg=BG_COLOR,
            highlightthickness=0
        )
        self.canvas.pack(padx=15, pady=5)

        self.canvas.bind("<Button-1>", self.on_click)

    def recalculate_year(self):
        jan1 = datetime.date(self.year.get(), 1, 1)
        self.start_day = (jan1.weekday() + 1) % 7 

    def on_year_change(self):
        self.recalculate_year()
        self.draw()

    def is_valid_cell(self, week, day):
        return not (week == 0 and day < self.start_day)

    def draw(self):
        self.canvas.delete("all")

        # months
        for m in range(1, 13):
            first = datetime.date(self.year.get(), m, 1)
            week = (first - datetime.date(self.year.get(), 1, 1)).days // 7
            x = LEFT_PADDING + week * (CELL_SIZE + CELL_GAP)
            self.canvas.create_text(
                x,
                TOP_PADDING - 15,
                text=MONTH_NAMES[m - 1],
                anchor="w"
            )

        for d, label in enumerate(DAY_LABELS):
            y = TOP_PADDING + d * (CELL_SIZE + CELL_GAP)
            self.canvas.create_text(10, y + CELL_SIZE / 2, text=label, anchor="w")

        for w in range(WEEKS):
            for d in range(DAYS):
                x = LEFT_PADDING + w * (CELL_SIZE + CELL_GAP)
                y = TOP_PADDING + d * (CELL_SIZE + CELL_GAP)

                color = BG_COLOR
                if self.is_valid_cell(w, d):
                    color = COLORS[self.grid_data[w][d]]

                self.canvas.create_rectangle(
                    x, y,
                    x + CELL_SIZE, y + CELL_SIZE,
                    fill=color,
                    outline=""
                )

    def on_click(self, event):
        w = (event.x - LEFT_PADDING) // (CELL_SIZE + CELL_GAP)
        d = (event.y - TOP_PADDING) // (CELL_SIZE + CELL_GAP)

        if 0 <= w < WEEKS and 0 <= d < DAYS and self.is_valid_cell(w, d):
            self.grid_data[w][d] = (self.grid_data[w][d] + 1) % 5
            self.draw()

    def push_to_repo(self):
        try:
            engine = GitArtEngine(self.repo_path)
        except RuntimeError as e:
            messagebox.showerror("Error", str(e))
            return

        year = self.year.get()

        for w in range(WEEKS):
            for d in range(DAYS):
                if self.is_valid_cell(w, d):
                    level = self.grid_data[w][d]
                    if level > 0:
                        date = week_day_to_date(year, w, d)
                        engine.create_commits_for_pixel(date, level)

        if messagebox.askyesno(
            "Confirm Push",
            "Будет выполнен git push --force.\n"
            "Продолжить?"
        ):
            try:
                engine.repo.git.push("--force")
                messagebox.showinfo("Success", "Коммиты отправлены на GitHub!")
            except Exception as e:
                messagebox.showerror("Error", str(e))


if __name__ == "__main__":
    REPO_PATH = "git-art"
    app = GitArtEditor(REPO_PATH)
    app.mainloop()
