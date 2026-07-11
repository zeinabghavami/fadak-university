import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("فرم ثبت نام")
root.geometry("400x300")
root.resizable(False, False)
root.configure(background="pink")


def submit():
    name = entry_name.get()
    lastname = entry_lastname.get()
    title = combo_title.get()
    gender = "خانم" if gender_var.get() == 1 else "آقا"

    if not name or not lastname or not title:
        label_result.config(
            text="لطفا تمام فیلد ها را پر کنید",
            foreground="#c0392b"
        )
        return

    message = f"{gender} {title} {name} {lastname} خوش آمدید"
    label_result.config(
        text=message,
        foreground="#27ae60"
    )


card = ttk.Frame(root, padding=20)
card.place(relx=0.5, rely=0.5, anchor="center")

title_label = ttk.Label(
    card,
    text="فرم ثبت اطلاعات",
    font=("Yekan Bakh", 14, "bold"),
    foreground="#2c3e50"
)
title_label.grid(row=0, column=0, columnspan=2, pady=(0, 15))

ttk.Label(card, text="نام").grid(row=1, column=1, sticky="w", pady=6)
entry_name = ttk.Entry(card, width=25)
entry_name.grid(row=1, column=0, pady=6)

ttk.Label(card, text="نام خانوادگی").grid(row=2, column=1, sticky="w", pady=6)
entry_lastname = ttk.Entry(card, width=25)
entry_lastname.grid(row=2, column=0, pady=6)

ttk.Label(card, text="عنوان").grid(row=3, column=1, sticky="w", pady=6)
combo_title = ttk.Combobox(
    card,
    values=("دکتر", "مهندس", "استاد"),
    state="readonly",
    width=22,
    justify="right"
)
combo_title.grid(row=3, column=0, pady=6)

ttk.Label(card, text="جنسیت:").grid(row=4, column=1, sticky="w", pady=6)

gender_var = tk.IntVar(value=0)

gender_frame = ttk.Frame(card)
gender_frame.grid(row=4, column=0, sticky="e")

ttk.Radiobutton(
    gender_frame,
    text="خانم",
    variable=gender_var,
    value=1
).pack(side="right", padx=5)

ttk.Radiobutton(
    gender_frame,
    text="آقا",
    variable=gender_var,
    value=0
).pack(side="right", padx=5)

submit_btn = ttk.Button(
    card,
    text="ثبت اطلاعات",
    command=submit
)
submit_btn.grid(row=5, column=0, columnspan=2, pady=15)

label_result = ttk.Label(
    card,
    text="",
    font=("Yekan Bakh", 11, "bold")
)
label_result.grid(row=6, column=0, columnspan=2)

root.mainloop()