# دفتر نمره و کارنامه - نسخه پایتون
# یه برنامه ساده با پنجره گرافیکی برای ثبت نمره دانش‌آموزا

import json
import os
import tkinter as tk
from tkinter import messagebox

FILE_NAME = "data.json"

# رنگا: مشکی و قرمز
BG = "#0d0d0d"
CARD = "#1c1c1c"
RED = "#e02334"
TEXT = "#f5f5f5"


def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, encoding="utf-8") as f:
            return json.load(f)
    return {"students": {}}  # اسم: {درس: نمره}


def save_data():
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


data = load_data()


def average_of(name):
    grades = data["students"].get(name, {})
    if not grades:
        return 0
    return sum(grades.values()) / len(grades)


def refresh():
    # لیست دانش‌آموزا رو از اول می‌کشیم
    for widget in list_frame.winfo_children():
        widget.destroy()
    # رتبه‌بندی بر اساس معدل
    names = sorted(data["students"], key=average_of, reverse=True)
    for i, name in enumerate(names, 1):
        row = tk.Frame(list_frame, bg=CARD)
        row.pack(fill="x", padx=8, pady=4)
        tk.Label(row, text=f"{i}. {name}", bg=CARD, fg=TEXT,
                 font=("Tahoma", 12)).pack(side="right", padx=8, pady=6)
        tk.Label(row, text=f"معدل: {average_of(name):.2f}", bg=CARD, fg=RED,
                 font=("Tahoma", 12, "bold")).pack(side="right", padx=8)
        tk.Button(row, text="کارنامه", bg=RED, fg="white",
                  font=("Tahoma", 10),
                  command=lambda n=name: report_card(n)
                  ).pack(side="left", padx=4, pady=4)


def add_student():
    name = name_entry.get().strip()
    if not name:
        return
    if name in data["students"]:
        messagebox.showinfo("اوه", "این دانش‌آموز قبلاً هست!")
        return
    data["students"][name] = {}
    name_entry.delete(0, "end")
    save_data()
    refresh()


def add_grade():
    name = name_entry.get().strip()
    subject = subject_entry.get().strip()
    if name not in data["students"]:
        messagebox.showinfo("اوه", "اول دانش‌آموز رو اضافه کن!")
        return
    if not subject:
        messagebox.showinfo("اوه", "اسم درس رو بنویس!")
        return
    try:
        score = float(score_entry.get())
    except ValueError:
        messagebox.showinfo("اوه", "نمره باید عدد باشه!")
        return
    if score < 0 or score > 20:
        messagebox.showinfo("اوه", "نمره باید بین ۰ تا ۲۰ باشه!")
        return
    data["students"][name][subject] = score
    subject_entry.delete(0, "end")
    score_entry.delete(0, "end")
    save_data()
    refresh()


def report_card(name):
    grades = data["students"][name]
    if not grades:
        messagebox.showinfo("کارنامه " + name, "هنوز نمره‌ای نداره.")
        return
    lines = [f"{subject} : {score}" for subject, score in grades.items()]
    lines.append("----------------")
    lines.append(f"معدل: {average_of(name):.2f}")
    messagebox.showinfo("کارنامه " + name, "\n".join(lines))


# ساخت پنجره
window = tk.Tk()
window.title("دفتر نمره و کارنامه")
window.geometry("560x640")
window.configure(bg=BG)

tk.Label(window, text="دفتر نمره و کارنامه", bg=BG, fg=RED,
         font=("Tahoma", 20, "bold")).pack(pady=12)

# ردیف اضافه کردن دانش‌آموز
top = tk.Frame(window, bg=BG)
top.pack(pady=6)
name_entry = tk.Entry(top, font=("Tahoma", 12), width=22)
name_entry.pack(side="right", padx=4)
tk.Button(top, text="اضافه کن", bg=RED, fg="white",
          font=("Tahoma", 11, "bold"), command=add_student).pack(side="right")

# ردیف ثبت نمره
mid = tk.Frame(window, bg=BG)
mid.pack(pady=6)
tk.Label(mid, text="درس:", bg=BG, fg=TEXT,
         font=("Tahoma", 11)).pack(side="right")
subject_entry = tk.Entry(mid, font=("Tahoma", 12), width=14)
subject_entry.pack(side="right", padx=4)
tk.Label(mid, text="نمره:", bg=BG, fg=TEXT,
         font=("Tahoma", 11)).pack(side="right")
score_entry = tk.Entry(mid, font=("Tahoma", 12), width=6)
score_entry.pack(side="right", padx=4)
tk.Button(mid, text="ثبت نمره", bg=RED, fg="white",
          font=("Tahoma", 11, "bold"), command=add_grade).pack(side="right")

tk.Label(window, text="رتبه‌بندی کلاس بر اساس معدل", bg=BG, fg=TEXT,
         font=("Tahoma", 11)).pack(pady=8)

list_frame = tk.Frame(window, bg=BG)
list_frame.pack(fill="both", expand=True)

refresh()
window.mainloop()
