# پنل حاضر غایب - نسخه پایتون
# یه برنامه ساده با پنجره گرافیکی برای حضور و غیاب کلاس

import json
import os
import tkinter as tk
from tkinter import messagebox
from datetime import date

FILE_NAME = "data.json"

# رنگا: مشکی، سبز، آبی لجنی
BG = "#0a0f0d"
CARD = "#12211a"
GREEN = "#1fae6b"
BLUE = "#3d6b7a"
TEXT = "#e8f5ee"


def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, encoding="utf-8") as f:
            return json.load(f)
    return {"students": [], "records": {}}


def save_data():
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


data = load_data()
today = str(date.today())
if today not in data["records"]:
    data["records"][today] = {}


def refresh():
    # لیست رو از اول می‌کشیم
    for widget in list_frame.winfo_children():
        widget.destroy()
    for name in data["students"]:
        row = tk.Frame(list_frame, bg=CARD)
        row.pack(fill="x", padx=8, pady=4)
        status = data["records"][today].get(name, "-")
        tk.Label(row, text=name, bg=CARD, fg=TEXT,
                 font=("Tahoma", 12)).pack(side="right", padx=8, pady=6)
        tk.Label(row, text=status, bg=CARD, fg=GREEN,
                 font=("Tahoma", 12, "bold")).pack(side="right", padx=8)
        for label in ["موجه", "تأخیر", "غایب", "حاضر"]:
            tk.Button(row, text=label, bg=BLUE, fg="white",
                      font=("Tahoma", 10),
                      command=lambda n=name, s=label: set_status(n, s)
                      ).pack(side="left", padx=2, pady=4)
    # آمار امروز
    rec = data["records"][today]
    present = list(rec.values()).count("حاضر")
    absent = list(rec.values()).count("غایب")
    stats.config(text=f"امروز: {present} حاضر، {absent} غایب، "
                      f"{len(data['students'])} نفر کل")


def set_status(name, status):
    data["records"][today][name] = status
    save_data()
    refresh()


def add_student():
    name = entry.get().strip()
    if not name:
        return
    if name in data["students"]:
        messagebox.showinfo("اوه", "این دانش‌آموز قبلاً هست!")
        return
    data["students"].append(name)
    entry.delete(0, "end")
    save_data()
    refresh()


def absentees():
    rec = data["records"][today]
    names = [n for n, s in rec.items() if s == "غایب"]
    if names:
        messagebox.showinfo("غایبای امروز", "\n".join(names))
    else:
        messagebox.showinfo("غایبای امروز", "امروز کسی غایب نیست :)")


# ساخت پنجره
window = tk.Tk()
window.title("پنل حاضر غایب")
window.geometry("560x620")
window.configure(bg=BG)

tk.Label(window, text="پنل حاضر غایب", bg=BG, fg=GREEN,
         font=("Tahoma", 20, "bold")).pack(pady=12)
tk.Label(window, text=f"تاریخ امروز: {today}", bg=BG, fg=TEXT,
         font=("Tahoma", 11)).pack()

top = tk.Frame(window, bg=BG)
top.pack(pady=10)
entry = tk.Entry(top, font=("Tahoma", 12), width=24)
entry.pack(side="right", padx=4)
tk.Button(top, text="اضافه کن", bg=GREEN, fg="white",
          font=("Tahoma", 11, "bold"), command=add_student).pack(side="right")
tk.Button(top, text="غایبای امروز", bg=BLUE, fg="white",
          font=("Tahoma", 11), command=absentees).pack(side="right", padx=4)

stats = tk.Label(window, text="", bg=BG, fg=TEXT, font=("Tahoma", 11))
stats.pack(pady=4)

list_frame = tk.Frame(window, bg=BG)
list_frame.pack(fill="both", expand=True)

refresh()
window.mainloop()
