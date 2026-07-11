"""
پروژه سیستم رزرو بلیط
توسعه داده شده با: Python + Tkinter + SQLite
"""

from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3
import os
from datetime import datetime

# ===========================
# ایجاد پنجره اصلی
# ===========================

window = Tk()
window.title("سیستم رزرو بلیط")
window.geometry("800x800")
window.resizable(False, False)
window.config(bg="#E3F2FD")

# ===========================
# تعریف رنگ‌های ثابت برنامه
# ===========================

COLOR_BG = "#E3F2FD"
COLOR_WHITE = "#FFFFFF"
COLOR_BLUE = "#64B5F6"
COLOR_BLUE_DARK = "#1976D2"
COLOR_BLUE_NAVY = "#0D47A1"
COLOR_TEXT = "#0D47A1"

# ===========================
# اتصال به دیتابیس
# ===========================

conn = sqlite3.connect("projee.db")
cursor = conn.cursor()


# ===========================
# توابع کمکی
# ===========================

def get_transport_id(transport_type):
    cursor.execute("SELECT transport_id FROM transport WHERE type=?", (transport_type,))
    result = cursor.fetchone()
    return result[0] if result else None


def get_city_id(city_name):
    cursor.execute("SELECT city_id FROM city WHERE city_name=?", (city_name,))
    result = cursor.fetchone()
    return result[0] if result else None


# ===========================
# 1️⃣ ثبت رزرو جدید
# ===========================

def create_reservation():
    def save():
        transport = combo_transport.get()
        source = combo_source.get()
        destination = combo_destination.get()
        travel_date = entry_date.get()
        passengers = entry_passengers.get()

        if not transport or not source or not destination or not travel_date or not passengers:
            messagebox.showwarning("خطا", "لطفاً همه اطلاعات را وارد کنید.")
            return

        if not travel_date.isdigit() or len(travel_date) != 8:
            messagebox.showwarning("خطا", "تاریخ باید ۸ رقم باشد (مثال: 14020101)")
            return

        try:
            passengers = int(passengers)
            if passengers <= 0:
                messagebox.showwarning("خطا", "تعداد مسافر باید بیشتر از صفر باشد.")
                return
        except ValueError:
            messagebox.showwarning("خطا", "تعداد مسافر باید عدد باشد.")
            return

        transport_id = get_transport_id(transport)
        source_id = get_city_id(source)
        destination_id = get_city_id(destination)

        if not transport_id or not source_id or not destination_id:
            messagebox.showwarning("خطا", "اطلاعات وارد شده معتبر نیست.")
            return

        cursor.execute(
            "SELECT price FROM price WHERE transport_id=? AND source_id=? AND destination_id=?",
            (transport_id, source_id, destination_id)
        )

        result = cursor.fetchone()

        if result is None:
            messagebox.showwarning("خطا", "برای این مسیر قیمت ثبت نشده است.\nلطفاً ابتدا مسیر را ثبت کنید.")
            return

        total_price = result[0] * passengers

        cursor.execute(
            """
            INSERT INTO reservation
            (transport_id, source_id, destination_id, travel_date, passengers, total_price)
            VALUES (?,?,?,?,?,?)
            """,
            (transport_id, source_id, destination_id, travel_date, passengers, total_price)
        )

        conn.commit()

        reservation_id = cursor.lastrowid

        messagebox.showinfo(
            "موفق",
            f"رزرو با موفقیت ثبت شد.\n\n"
            f"شماره رزرو: {reservation_id}\n"
            f"قیمت کل: {total_price:,} تومان"
        )

        reservation_window.destroy()

    reservation_window = Toplevel(window)
    reservation_window.title("ثبت رزرو")
    reservation_window.geometry("400x500")
    reservation_window.config(bg=COLOR_BG)

    Label(reservation_window, text="ثبت رزرو جدید", font=("Arial", 16, "bold"),
          bg=COLOR_BG, fg=COLOR_TEXT).pack(pady=15)

    cursor.execute("SELECT type FROM transport")
    transport_list = [row[0] for row in cursor.fetchall()]

    cursor.execute("SELECT city_name FROM city")
    city_list = [row[0] for row in cursor.fetchall()]

    Label(reservation_window, text="نوع وسیله نقلیه", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    combo_transport = ttk.Combobox(reservation_window, values=transport_list, state="readonly")
    combo_transport.pack(pady=5)

    Label(reservation_window, text="مبدا", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    combo_source = ttk.Combobox(reservation_window, values=city_list, state="readonly")
    combo_source.pack(pady=5)

    Label(reservation_window, text="مقصد", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    combo_destination = ttk.Combobox(reservation_window, values=city_list, state="readonly")
    combo_destination.pack(pady=5)

    Label(reservation_window, text="تاریخ سفر (مثال: 14020101)", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    entry_date = Entry(reservation_window, bg=COLOR_WHITE, fg=COLOR_TEXT)
    entry_date.pack(pady=5)

    def set_today():
        today = datetime.now().strftime("%Y%m%d")
        entry_date.delete(0, END)
        entry_date.insert(0, today)

    Button(reservation_window, text="تاریخ امروز", bg=COLOR_BLUE, fg=COLOR_WHITE,
           font=("Arial", 11), bd=0, padx=15, pady=5, cursor="hand2", command=set_today).pack(pady=2)

    Label(reservation_window, text="تعداد مسافر", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    entry_passengers = Entry(reservation_window, bg=COLOR_WHITE, fg=COLOR_TEXT)
    entry_passengers.pack(pady=5)

    Button(reservation_window, text="ثبت رزرو", bg=COLOR_BLUE_DARK, fg=COLOR_WHITE,
           font=("Arial", 12, "bold"), bd=0, padx=30, pady=10, cursor="hand2", command=save).pack(pady=20)


# ===========================
# 2️⃣ جستجوی رزرو
# ===========================

def signin():
    def searchDb():
        travel_date = entry_date.get()

        if not travel_date:
            messagebox.showwarning("خطا", "لطفاً تاریخ را وارد کنید.")
            return

        if not travel_date.isdigit() or len(travel_date) != 8:
            messagebox.showwarning("خطا", "تاریخ باید ۸ رقم باشد (مثال: 14020101)")
            return

        cursor.execute(
            """
            SELECT r.reservation_id, t.type, c1.city_name, c2.city_name, 
                   r.travel_date, r.passengers, r.total_price
            FROM reservation r
            JOIN transport t ON r.transport_id = t.transport_id
            JOIN city c1 ON r.source_id = c1.city_id
            JOIN city c2 ON r.destination_id = c2.city_id
            WHERE r.travel_date=?
            """,
            (travel_date,)
        )

        result = cursor.fetchall()

        if result:
            result_text = f"تعداد {len(result)} رزرو پیدا شد:\n\n"
            for row in result:
                result_text += f"شماره: {row[0]}\n"
                result_text += f"وسیله: {row[1]}\n"
                result_text += f"از: {row[2]} به: {row[3]}\n"
                result_text += f"تاریخ: {row[4]}\n"
                result_text += f"مسافر: {row[5]}\n"
                result_text += f"قیمت: {row[6]:,} تومان\n"
                result_text += "-" * 35 + "\n"

            messagebox.showinfo("نتایج جستجو", result_text)
            signin_window.place_forget()
        else:
            messagebox.showwarning("خطا", "رزروی با این تاریخ پیدا نشد.")

    signin_window = Frame(window, bg=COLOR_WHITE, bd=3, relief=RAISED, width=400, height=250)
    signin_window.pack_propagate(False)
    signin_window.place(x=200, y=200)

    Label(signin_window, text="جستجوی رزرو", font=("Arial", 16, "bold"), bg=COLOR_WHITE, fg=COLOR_TEXT).pack(pady=15)
    Label(signin_window, text="تاریخ سفر", bg=COLOR_WHITE, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    entry_date = Entry(signin_window, bg=COLOR_BG, fg=COLOR_TEXT)
    entry_date.pack(pady=5)

    Button(signin_window, text="جستجو", bg=COLOR_BLUE, fg=COLOR_WHITE,
           font=("Arial", 11), bd=0, padx=20, pady=8, cursor="hand2", command=searchDb).pack(pady=10)

    def cancel():
        signin_window.place_forget()

    Button(signin_window, text="انصراف", bg=COLOR_BLUE_DARK, fg=COLOR_WHITE,
           font=("Arial", 11), bd=0, padx=20, pady=5, cursor="hand2", command=cancel).pack(pady=5)


# ===========================
# 3️⃣ ویرایش رزرو
# ===========================

def edit_reservation():
    def update():
        rid = entry_id.get()
        new_date = entry_date.get()
        new_passengers = entry_passengers.get()

        if not rid or not new_date or not new_passengers:
            messagebox.showwarning("خطا", "همه فیلدها را پر کنید.")
            return

        if not new_date.isdigit() or len(new_date) != 8:
            messagebox.showwarning("خطا", "تاریخ باید ۸ رقم باشد (مثال: 14020101)")
            return

        try:
            new_passengers = int(new_passengers)
        except ValueError:
            messagebox.showwarning("خطا", "تعداد مسافر باید عدد باشد.")
            return

        cursor.execute(
            "UPDATE reservation SET travel_date=?, passengers=? WHERE reservation_id=?",
            (new_date, new_passengers, rid)
        )
        conn.commit()

        if cursor.rowcount == 0:
            messagebox.showwarning("خطا", "رزرو پیدا نشد.")
        else:
            messagebox.showinfo("موفق", "رزرو با موفقیت ویرایش شد.")
            edit_window.destroy()

    edit_window = Toplevel(window)
    edit_window.title("ویرایش رزرو")
    edit_window.geometry("300x300")
    edit_window.config(bg=COLOR_BG)

    Label(edit_window, text="ویرایش رزرو", font=("Arial", 16, "bold"), bg=COLOR_BG, fg=COLOR_TEXT).pack(pady=15)
    Label(edit_window, text="شماره رزرو", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    entry_id = Entry(edit_window, bg=COLOR_WHITE, fg=COLOR_TEXT)
    entry_id.pack(pady=5)

    Label(edit_window, text="تاریخ جدید", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    entry_date = Entry(edit_window, bg=COLOR_WHITE, fg=COLOR_TEXT)
    entry_date.pack(pady=5)

    Label(edit_window, text="تعداد مسافر جدید", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    entry_passengers = Entry(edit_window, bg=COLOR_WHITE, fg=COLOR_TEXT)
    entry_passengers.pack(pady=5)

    Button(edit_window, text="ویرایش", bg=COLOR_BLUE_DARK, fg=COLOR_WHITE,
           font=("Arial", 11), bd=0, padx=25, pady=8, cursor="hand2", command=update).pack(pady=10)


# ===========================
# 4️⃣ حذف رزرو
# ===========================

def delete_reservation():
    def removeDb():
        reservation = entry_id.get()

        if not reservation:
            messagebox.showwarning("خطا", "لطفاً شماره رزرو را وارد کنید.")
            return

        if not messagebox.askyesno("تایید حذف", "آیا از حذف این رزرو مطمئن هستید؟"):
            return

        cursor.execute("DELETE FROM reservation WHERE reservation_id=?", (reservation,))
        conn.commit()

        if cursor.rowcount == 0:
            messagebox.showwarning("خطا", "رزرو پیدا نشد.")
        else:
            messagebox.showinfo("موفق", "رزرو با موفقیت حذف شد.")
            delete_window.place_forget()

    delete_window = Frame(window, bg=COLOR_WHITE, bd=3, relief=RAISED, width=400, height=250)
    delete_window.pack_propagate(False)
    delete_window.place(x=200, y=200)

    Label(delete_window, text="حذف رزرو", font=("Arial", 16, "bold"), bg=COLOR_WHITE, fg=COLOR_TEXT).pack(pady=15)
    Label(delete_window, text="شماره رزرو", bg=COLOR_WHITE, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    entry_id = Entry(delete_window, bg=COLOR_BG, fg=COLOR_TEXT)
    entry_id.pack(pady=5)

    Button(delete_window, text="حذف", bg=COLOR_BLUE_DARK, fg=COLOR_WHITE,
           font=("Arial", 11), bd=0, padx=25, pady=8, cursor="hand2", command=removeDb).pack(pady=10)

    def cancel():
        delete_window.place_forget()

    Button(delete_window, text="انصراف", bg=COLOR_BLUE, fg=COLOR_WHITE,
           font=("Arial", 11), bd=0, padx=20, pady=5, cursor="hand2", command=cancel).pack(pady=5)


# ===========================
# 5️⃣ ثبت مسیر و قیمت
# ===========================

def create_price():
    def save():
        transport = combo_transport.get()
        source = combo_source.get()
        destination = combo_destination.get()
        price = entry_price.get()

        if not transport or not source or not destination or not price:
            messagebox.showwarning("خطا", "همه فیلدها را پر کنید.")
            return

        try:
            price = int(price)
            if price <= 0:
                messagebox.showwarning("خطا", "قیمت باید بیشتر از صفر باشد.")
                return
        except ValueError:
            messagebox.showwarning("خطا", "قیمت باید عدد باشد.")
            return

        transport_id = get_transport_id(transport)
        source_id = get_city_id(source)
        destination_id = get_city_id(destination)

        if not transport_id or not source_id or not destination_id:
            messagebox.showwarning("خطا", "اطلاعات وارد شده معتبر نیست.")
            return

        cursor.execute(
            "SELECT price_id FROM price WHERE transport_id=? AND source_id=? AND destination_id=?",
            (transport_id, source_id, destination_id)
        )
        if cursor.fetchone():
            messagebox.showwarning("خطا", "این مسیر قبلاً ثبت شده است.")
            return

        cursor.execute(
            "INSERT INTO price (transport_id, source_id, destination_id, price) VALUES (?,?,?,?)",
            (transport_id, source_id, destination_id, price)
        )
        conn.commit()
        messagebox.showinfo("موفق", f"مسیر با قیمت {price:,} تومان ثبت شد.")
        price_window.destroy()

    price_window = Toplevel(window)
    price_window.title("ثبت مسیر")
    price_window.geometry("400x400")
    price_window.config(bg=COLOR_BG)

    Label(price_window, text="ثبت مسیر و قیمت", font=("Arial", 16, "bold"), bg=COLOR_BG, fg=COLOR_TEXT).pack(pady=15)

    cursor.execute("SELECT type FROM transport")
    transport_list = [i[0] for i in cursor.fetchall()]

    cursor.execute("SELECT city_name FROM city")
    city_list = [i[0] for i in cursor.fetchall()]

    Label(price_window, text="وسیله", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    combo_transport = ttk.Combobox(price_window, values=transport_list, state="readonly")
    combo_transport.pack(pady=5)

    Label(price_window, text="مبدا", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    combo_source = ttk.Combobox(price_window, values=city_list, state="readonly")
    combo_source.pack(pady=5)

    Label(price_window, text="مقصد", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    combo_destination = ttk.Combobox(price_window, values=city_list, state="readonly")
    combo_destination.pack(pady=5)

    Label(price_window, text="قیمت", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    entry_price = Entry(price_window, bg=COLOR_WHITE, fg=COLOR_TEXT)
    entry_price.pack(pady=5)

    Button(price_window, text="ذخیره", bg=COLOR_BLUE_DARK, fg=COLOR_WHITE,
           font=("Arial", 12, "bold"), bd=0, padx=30, pady=10, cursor="hand2", command=save).pack(pady=15)


# ===========================
# 6️⃣ حذف مسیر
# ===========================

def delete_price():
    def removeDb():
        pid = entry_id.get()

        if not pid:
            messagebox.showwarning("خطا", "لطفاً شناسه مسیر را وارد کنید.")
            return

        if not messagebox.askyesno("تایید حذف", "آیا از حذف این مسیر مطمئن هستید؟"):
            return

        cursor.execute("DELETE FROM price WHERE price_id=?", (pid,))
        conn.commit()

        if cursor.rowcount == 0:
            messagebox.showwarning("خطا", "شناسه پیدا نشد.")
        else:
            messagebox.showinfo("موفق", "مسیر با موفقیت حذف شد.")
            delete_window.destroy()

    delete_window = Toplevel(window)
    delete_window.geometry("300x200")
    delete_window.config(bg=COLOR_BG)

    Label(delete_window, text="حذف مسیر", font=("Arial", 16, "bold"), bg=COLOR_BG, fg=COLOR_TEXT).pack(pady=15)
    Label(delete_window, text="شناسه مسیر", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    entry_id = Entry(delete_window, bg=COLOR_WHITE, fg=COLOR_TEXT)
    entry_id.pack(pady=5)

    Button(delete_window, text="حذف", bg=COLOR_BLUE_DARK, fg=COLOR_WHITE,
           font=("Arial", 11), bd=0, padx=25, pady=8, cursor="hand2", command=removeDb).pack(pady=10)


# ===========================
# 7️⃣ ویرایش قیمت
# ===========================

def edit_price():
    def update_price():
        pid = entry_id.get()
        new_price = entry_price.get()

        if not pid or not new_price:
            messagebox.showwarning("خطا", "همه فیلدها را پر کنید.")
            return

        try:
            new_price = int(new_price)
        except ValueError:
            messagebox.showwarning("خطا", "قیمت باید عدد باشد.")
            return

        cursor.execute("UPDATE price SET price=? WHERE price_id=?", (new_price, pid))
        conn.commit()

        if cursor.rowcount == 0:
            messagebox.showwarning("خطا", "شناسه پیدا نشد.")
        else:
            messagebox.showinfo("موفق", f"قیمت به {new_price:,} تومان ویرایش شد.")
            edit_window.destroy()

    edit_window = Toplevel(window)
    edit_window.geometry("300x250")
    edit_window.config(bg=COLOR_BG)

    Label(edit_window, text="ویرایش قیمت", font=("Arial", 16, "bold"), bg=COLOR_BG, fg=COLOR_TEXT).pack(pady=15)
    Label(edit_window, text="شناسه مسیر", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    entry_id = Entry(edit_window, bg=COLOR_WHITE, fg=COLOR_TEXT)
    entry_id.pack(pady=5)

    Label(edit_window, text="قیمت جدید", bg=COLOR_BG, fg=COLOR_TEXT, font=("Arial", 12)).pack(pady=5)
    entry_price = Entry(edit_window, bg=COLOR_WHITE, fg=COLOR_TEXT)
    entry_price.pack(pady=5)

    Button(edit_window, text="ویرایش", bg=COLOR_BLUE_DARK, fg=COLOR_WHITE,
           font=("Arial", 11), bd=0, padx=25, pady=8, cursor="hand2", command=update_price).pack(pady=10)


# ===========================
# صفحه اصلی
# ===========================

main_frame = Frame(window, bg=COLOR_BG, width=800, height=800)
main_frame.pack(fill=BOTH, expand=True)

Label(main_frame, text="سیستم رزرو بلیط", font=("Arial", 32, "bold"),
      bg=COLOR_BG, fg=COLOR_BLUE_NAVY).pack(pady=60)

Label(main_frame, text="لطفاً از منوی بالا گزینه مورد نظر را انتخاب کنید",
      font=("Arial", 14), bg=COLOR_BG, fg=COLOR_BLUE_DARK).pack(pady=10)

Frame(main_frame, bg=COLOR_BLUE, height=3, width=400).pack(pady=30)


# ===========================
# منوی اصلی
# ===========================

menubar = Menu(window, bg=COLOR_BLUE_NAVY, fg=COLOR_WHITE,
               activebackground=COLOR_BLUE, activeforeground=COLOR_WHITE,
               font=("Arial", 13))

window.configure(menu=menubar)

# منوی مدیریت رزرو
reservation_menu = Menu(menubar, tearoff=0, bg=COLOR_BLUE_DARK, fg=COLOR_WHITE,
                        activebackground=COLOR_BLUE, activeforeground=COLOR_WHITE,
                        font=("Arial", 12))

reservation_menu.add_command(label="ثبت رزرو جدید", command=create_reservation)
reservation_menu.add_command(label="جستجوی رزرو", command=signin)
reservation_menu.add_command(label="ویرایش رزرو", command=edit_reservation)
reservation_menu.add_command(label="حذف رزرو", command=delete_reservation)
menubar.add_cascade(label="مدیریت رزرو", menu=reservation_menu)

# منوی مدیریت مسیرها
price_menu = Menu(menubar, tearoff=0, bg=COLOR_BLUE_DARK, fg=COLOR_WHITE,
                  activebackground=COLOR_BLUE, activeforeground=COLOR_WHITE,
                  font=("Arial", 12))

price_menu.add_command(label="ثبت مسیر جدید", command=create_price)
price_menu.add_command(label="ویرایش قیمت", command=edit_price)
price_menu.add_command(label="حذف مسیر", command=delete_price)
menubar.add_cascade(label="مدیریت مسیرها", menu=price_menu)

# منوی خروج
exit_menu = Menu(menubar, tearoff=0, bg=COLOR_BLUE_DARK, fg=COLOR_WHITE,
                 activebackground=COLOR_BLUE, activeforeground=COLOR_WHITE,
                 font=("Arial", 12))

exit_menu.add_command(label="خروج از برنامه", command=window.destroy)
menubar.add_cascade(label="خروج", menu=exit_menu)

# ===========================
# اجرای برنامه
# ===========================

window.mainloop()