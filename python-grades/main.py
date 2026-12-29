# دفتر نمره و کارنامه - نسخه پایتون
# همون پنل وب، ولی با پایتون و پنجره گرافیکی :)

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
GRAY = "#999999"

# وزن هر نوع نمره
WEIGHTS = {"مستمر": 20, "میان‌ترم": 30, "پایانی": 50}


def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, encoding="utf-8") as f:
            return json.load(f)
    return {}  # ایمیل: {"name": اسم, "classes": {کلاس: {دانش‌آموز: {درس: {نوع: نمره}}}}}


def save_data():
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


data = load_data()
user = None      # ایمیل کاربر فعلی
my_classes = {}  # کلاسای کاربر فعلی


# ---------- حساب کتاب نمره‌ها ----------

def subject_average(scores):
    # میانگین وزن‌دار یه درس
    total = 0
    weight_sum = 0
    for kind, score in scores.items():
        w = WEIGHTS.get(kind, 0)
        total += score * w
        weight_sum += w
    return total / weight_sum if weight_sum else 0


def student_average(subjects):
    if not subjects:
        return 0
    avgs = [subject_average(s) for s in subjects.values()]
    return sum(avgs) / len(avgs)


# ---------- صفحه ورود ----------

def show_login():
    clear(window)
    tk.Label(window, text="دفتر نمره و کارنامه", bg=BG, fg=RED,
             font=("Tahoma", 20, "bold")).pack(pady=20)
    tk.Label(window, text="برای ورود، اسم و ایمیلت رو بنویس", bg=BG,
             fg=TEXT, font=("Tahoma", 11)).pack(pady=6)

    name_entry = tk.Entry(window, font=("Tahoma", 12), width=28)
    name_entry.pack(pady=5)
    name_entry.insert(0, "")
    tk.Label(window, text="اسم", bg=BG, fg=GRAY,
             font=("Tahoma", 10)).pack()

    email_entry = tk.Entry(window, font=("Tahoma", 12), width=28)
    email_entry.pack(pady=5)
    tk.Label(window, text="ایمیل", bg=BG, fg=GRAY,
             font=("Tahoma", 10)).pack()

    def login():
        global user, my_classes
        name = name_entry.get().strip()
        email = email_entry.get().strip().lower()
        if not name or "@" not in email or "." not in email:
            messagebox.showinfo("اوه", "اسم و یه ایمیل درست بنویس!")
            return
        if email not in data:
            data[email] = {"name": name, "classes": {}}
            save_data()
        user = email
        my_classes = data[email]["classes"]
        show_panel()

    tk.Button(window, text="ورود", bg=RED, fg="white",
              font=("Tahoma", 12, "bold"), width=20,
              command=login).pack(pady=14)
    tk.Label(window, text="اطلاعات هر ایمیل جدا روی همین دستگاه ذخیره می‌شه",
             bg=BG, fg=GRAY, font=("Tahoma", 9)).pack()


# ---------- پنل اصلی ----------

def show_panel():
    clear(window)
    top = tk.Frame(window, bg=BG)
    top.pack(fill="x", padx=10, pady=8)
    tk.Label(top, text="دفتر نمره و کارنامه", bg=BG, fg=RED,
             font=("Tahoma", 16, "bold")).pack(side="right")
    tk.Button(top, text="خروج", bg=CARD, fg=TEXT, font=("Tahoma", 10),
              command=show_login).pack(side="left")
    tk.Label(window, text=f"{data[user]['name']} - {user}", bg=BG,
             fg=GRAY, font=("Tahoma", 10)).pack()

    # ساخت کلاس
    row = tk.Frame(window, bg=BG)
    row.pack(pady=8)
    class_entry = tk.Entry(row, font=("Tahoma", 12), width=20)
    class_entry.pack(side="right", padx=4)
    tk.Button(row, text="کلاس جدید", bg=RED, fg="white",
              font=("Tahoma", 11, "bold"),
              command=lambda: add_class(class_entry)).pack(side="right")

    # انتخاب کلاس
    tk.Label(window, text="کلاسا (روی هر کدوم بزن):", bg=BG, fg=TEXT,
             font=("Tahoma", 11)).pack(pady=4)
    list_frame = tk.Frame(window, bg=BG)
    list_frame.pack(fill="both", expand=True, padx=10)
    if not my_classes:
        tk.Label(list_frame, text="هنوز کلاسی نداری", bg=BG, fg=GRAY,
                 font=("Tahoma", 11)).pack(pady=10)
    for class_name in my_classes:
        count = len(my_classes[class_name])
        tk.Button(list_frame, text=f"{class_name}  ({count} دانش‌آموز)",
                  bg=CARD, fg=TEXT, font=("Tahoma", 12), width=40,
                  command=lambda c=class_name: show_class(c)).pack(pady=4)


def add_class(entry):
    name = entry.get().strip()
    if not name:
        return
    if name in my_classes:
        messagebox.showinfo("اوه", "این کلاس قبلاً هست!")
        return
    my_classes[name] = {}
    save_data()
    show_panel()


# ---------- صفحه یه کلاس ----------

def show_class(class_name):
    clear(window)
    students = my_classes[class_name]

    top = tk.Frame(window, bg=BG)
    top.pack(fill="x", padx=10, pady=8)
    tk.Label(top, text=class_name, bg=BG, fg=RED,
             font=("Tahoma", 16, "bold")).pack(side="right")
    tk.Button(top, text="برگرد", bg=CARD, fg=TEXT, font=("Tahoma", 10),
              command=show_panel).pack(side="left")

    # اضافه کردن دانش‌آموز
    row = tk.Frame(window, bg=BG)
    row.pack(pady=6)
    name_entry = tk.Entry(row, font=("Tahoma", 12), width=20)
    name_entry.pack(side="right", padx=4)
    tk.Button(row, text="دانش‌آموز جدید", bg=RED, fg="white",
              font=("Tahoma", 11, "bold"),
              command=lambda: add_student(class_name, name_entry)
              ).pack(side="right")

    # ثبت نمره
    form = tk.Frame(window, bg=CARD)
    form.pack(padx=10, pady=8, fill="x")
    tk.Label(form, text="ثبت نمره", bg=CARD, fg=RED,
             font=("Tahoma", 12, "bold")).pack(pady=6)
    entries = {}
    for label in ["اسم دانش‌آموز", "درس", "نمره"]:
        tk.Label(form, text=label, bg=CARD, fg=TEXT,
                 font=("Tahoma", 10)).pack()
        e = tk.Entry(form, font=("Tahoma", 12), width=24)
        e.pack(pady=2)
        entries[label] = e
    kind = tk.StringVar(value="پایانی")
    kinds = tk.Frame(form, bg=CARD)
    kinds.pack(pady=4)
    for k in WEIGHTS:
        tk.Radiobutton(kinds, text=k, variable=kind, value=k, bg=CARD,
                       fg=TEXT, selectcolor=BG,
                       font=("Tahoma", 10)).pack(side="right", padx=4)
    tk.Button(form, text="ثبت نمره", bg=RED, fg="white",
              font=("Tahoma", 11, "bold"),
              command=lambda: add_grade(class_name, entries, kind)
              ).pack(pady=8)

    # رتبه‌بندی
    tk.Label(window, text="رتبه‌بندی کلاس بر اساس معدل", bg=BG, fg=TEXT,
             font=("Tahoma", 11)).pack(pady=6)
    list_frame = tk.Frame(window, bg=BG)
    list_frame.pack(fill="both", expand=True, padx=10)
    names = sorted(students, key=lambda n: student_average(students[n]),
                   reverse=True)
    if not names:
        tk.Label(list_frame, text="هنوز دانش‌آموزی نیست", bg=BG, fg=GRAY,
                 font=("Tahoma", 11)).pack()
    for i, name in enumerate(names, 1):
        r = tk.Frame(list_frame, bg=CARD)
        r.pack(fill="x", pady=3)
        tk.Label(r, text=f"{i}. {name}", bg=CARD, fg=TEXT,
                 font=("Tahoma", 12)).pack(side="right", padx=8, pady=5)
        tk.Label(r, text=f"معدل {student_average(students[name]):.2f}",
                 bg=CARD, fg=RED,
                 font=("Tahoma", 12, "bold")).pack(side="right", padx=8)
        tk.Button(r, text="کارنامه", bg=RED, fg="white",
                  font=("Tahoma", 10),
                  command=lambda n=name: report_card(class_name, n)
                  ).pack(side="left", padx=4)


def add_student(class_name, entry):
    name = entry.get().strip()
    if not name:
        return
    if name in my_classes[class_name]:
        messagebox.showinfo("اوه", "این دانش‌آموز قبلاً هست!")
        return
    my_classes[class_name][name] = {}
    save_data()
    show_class(class_name)


def add_grade(class_name, entries, kind):
    name = entries["اسم دانش‌آموز"].get().strip()
    subject = entries["درس"].get().strip()
    students = my_classes[class_name]
    if name not in students:
        messagebox.showinfo("اوه", "اول دانش‌آموز رو اضافه کن!")
        return
    if not subject:
        messagebox.showinfo("اوه", "اسم درس رو بنویس!")
        return
    try:
        score = float(entries["نمره"].get())
    except ValueError:
        messagebox.showinfo("اوه", "نمره باید عدد باشه!")
        return
    if score < 0 or score > 20:
        messagebox.showinfo("اوه", "نمره باید بین ۰ تا ۲۰ باشه!")
        return
    students[name].setdefault(subject, {})[kind.get()] = score
    save_data()
    show_class(class_name)


def report_card(class_name, name):
    subjects = my_classes[class_name][name]
    if not subjects:
        messagebox.showinfo("کارنامه " + name, "هنوز نمره‌ای نداره.")
        return
    lines = []
    for subject, scores in subjects.items():
        detail = "، ".join(f"{k}: {v}" for k, v in scores.items())
        lines.append(f"{subject} ({detail}) = {subject_average(scores):.2f}")
    lines.append("----------------")
    lines.append(f"معدل: {student_average(subjects):.2f}")
    messagebox.showinfo("کارنامه " + name, "\n".join(lines))


def clear(frame):
    for widget in frame.winfo_children():
        widget.destroy()


window = tk.Tk()
window.title("دفتر نمره و کارنامه")
window.geometry("560x680")
window.configure(bg=BG)
show_login()
window.mainloop()
