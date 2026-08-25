import tkinter as tk
from datetime import datetime


class DigitalClock:

    def __init__(self, root):
        self.root = root

        self.root.title("⏰ Digital Clock")
        self.root.geometry("700x400")
        self.root.resizable(False, False)
        self.root.configure(bg="#0b0f14")

        self.create_ui()
        self.update_clock()

    # =====================================================
    # UI
    # =====================================================

    def create_ui(self):

        # Top title
        tk.Label(
            self.root,
            text="DIGITAL CLOCK",
            font=("Consolas", 18, "bold"),
            fg="#8c96a3",
            bg="#0b0f14"
        ).pack(pady=(35, 5))

        tk.Label(
            self.root,
            text="REAL-TIME SYSTEM CLOCK",
            font=("Consolas", 9),
            fg="#59636f",
            bg="#0b0f14"
        ).pack()

        # Clock display
        clock_frame = tk.Frame(
            self.root,
            bg="#111820",
            highlightbackground="#26313c",
            highlightthickness=2
        )
        clock_frame.pack(
            padx=40,
            pady=35,
            fill="x"
        )

        self.time_label = tk.Label(
            clock_frame,
            text="00:00:00",
            font=("Consolas", 58, "bold"),
            fg="#64e6a7",
            bg="#111820"
        )
        self.time_label.pack(pady=(30, 10))

        self.ampm_label = tk.Label(
            clock_frame,
            text="AM",
            font=("Consolas", 14, "bold"),
            fg="#64e6a7",
            bg="#111820"
        )
        self.ampm_label.pack(pady=(0, 25))

        # Date
        self.date_label = tk.Label(
            self.root,
            text="Monday, 01 January 2026",
            font=("Consolas", 15, "bold"),
            fg="#d4d9df",
            bg="#0b0f14"
        )
        self.date_label.pack(pady=5)

        # Status
        self.status_label = tk.Label(
            self.root,
            text="● CLOCK RUNNING",
            font=("Consolas", 9, "bold"),
            fg="#64e6a7",
            bg="#0b0f14"
        )
        self.status_label.pack(pady=15)

        tk.Label(
            self.root,
            text="Python • Tkinter • datetime",
            font=("Consolas", 8),
            fg="#4f5965",
            bg="#0b0f14"
        ).pack()

    # =====================================================
    # UPDATE CLOCK
    # =====================================================

    def update_clock(self):

        now = datetime.now()

        # 12-hour format
        current_time = now.strftime("%I:%M:%S")
        am_pm = now.strftime("%p")

        # Full date
        current_date = now.strftime("%A, %d %B %Y")

        self.time_label.config(
            text=current_time
        )

        self.ampm_label.config(
            text=am_pm
        )

        self.date_label.config(
            text=current_date
        )

        # Update every 1 second
        self.root.after(
            1000,
            self.update_clock
        )


# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = DigitalClock(root)

    root.mainloop()