import tkinter as tk
from email.mime import text
from struct import pack
from tkinter import ttk

from form1 import gender_frame


def change_theme(evente=None):
    theme=theme_combo.get()
    style.theme_use(theme)

root = tk.Tk()
root.title("تغییر تمtkinter")
root.geometry("350x250")

style = ttk.style()
#گرفتن لیست تم ها
themes = style.theme_names()
#عنوان
ttk.Label(root, text="انتخاب تم:",font=("Tahoma",11,)).pack(pady=10)

#انتخاب تمcombobox
theme_combo = ttk.Combobox(
    root,
    values=themes,
    state="readonly",
    font=("Tahoma",11),
    width=20
)
theme_combo.pack()

theme_combo.set(style.theme_use())
theme_combo.bind("<<comboboxs selected>>",change_theme())

#ویجت نمونه برای نمایش تفاوت تم ها
frame=ttk.Frame(root, padding=15)
frame.pack(expand=True, fill="both")

ttk.Button(frame, text="دکمه").pack(pady=5)
ttk.Entry(frame).pack(pady=5)
ttk.Combobox(frame, values=["گزینه1","گزینه2"]).pack(pady=5)

mFONT=("yekan bakh,",14)

style.configure(style="TCheckButton",background="white",font=mFONT)

gender=tk.IntVar(value=1)
ttk.radiobutton(frame,text="خانم", variable=gender, value=1).pack()
ttk.radiobutton(frame,text="اقا", variable=gender, value=0).pack()
ttk.checkbutton(frame,style="TCheckButton",text="فعال").pack(pady=5)


root.mainloop()