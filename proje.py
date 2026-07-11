from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sqlite3

from form1 import root

window = Tk()
window.title("سیستم رزرو بلیط")
window.geometry("800x800")
window.resizable(False, False)
window.config(bg="lightblue")

#===========================
# اتصال به دیتابیس
#===========================

conn = sqlite3.connect("projee.db")
cursor = conn.cursor()

reservationID = None

#===========================
# ثبت رزرو جدید
#===========================

def create_reservation():

    def save():

        transport = combo_transport.get()
        source = combo_source.get()
        destination = combo_destination.get()
        travel_date = entry_date.get()
        passengers = entry_passengers.get()

        if not transport or not source or not destination or not travel_date or not passengers:
            messagebox.showwarning(
                "خطا",
                "لطفاً همه اطلاعات را وارد کنید."
            )
            return

        cursor.execute(
            "SELECT transport_id FROM transport WHERE type=?",
            (transport,)
        )
        transport_id = cursor.fetchone()[0]

        cursor.execute(
            "SELECT city_id FROM city WHERE city_name=?",
            (source,)
        )
        source_id = cursor.fetchone()[0]

        cursor.execute(
            "SELECT city_id FROM city WHERE city_name=?",
            (destination,)
        )
        destination_id = cursor.fetchone()[0]

        cursor.execute(
            """
            SELECT price
            FROM price
            WHERE transport_id=?
            AND source_id=?
            AND destination_id=?
            """,
            (
                transport_id,
                source_id,
                destination_id
            )
        )

        result = cursor.fetchone()

        if result is None:

            messagebox.showwarning(
                "خطا",
                "برای این مسیر قیمت ثبت نشده است."
            )
            return

        total_price = result[0] * int(passengers)

        cursor.execute(
            """
            INSERT INTO reservation
            (
            transport_id,
            source_id,
            destination_id,
            travel_date,
            passengers,
            total_price
            )
            VALUES
            (?,?,?,?,?,?)
            """,
            (
                transport_id,
                source_id,
                destination_id,
                travel_date,
                passengers,
                total_price
            )
        )

        conn.commit()

        messagebox.showinfo(
            "موفق",
            "رزرو با موفقیت ثبت شد."
        )

        reservation_window.destroy()

    reservation_window = Toplevel(window)
    reservation_window.title("ثبت رزرو")
    reservation_window.geometry("400x500")
    reservation_window.config(bg="lightblue")
    # خواندن اطلاعات از دیتابیس

    cursor.execute("SELECT type FROM transport")
    transport_list = [row[0] for row in cursor.fetchall()]

    cursor.execute("SELECT city_name FROM city")
    city_list = [row[0] for row in cursor.fetchall()]

    # نوع وسیله

    Label(
        reservation_window,
        text="نوع وسیله نقلیه",
        bg="lightblue",
        font=("Arial",12)
    ).pack(pady=5)

    combo_transport = ttk.Combobox(
        reservation_window,
        values=transport_list,
        state="readonly"
    )
    combo_transport.pack(pady=5)

    # مبدا

    Label(
        reservation_window,
        text="مبدا",
        bg="lightblue",
        font=("Arial",12)
    ).pack(pady=5)

    combo_source = ttk.Combobox(
        reservation_window,
        values=city_list,
        state="readonly"
    )
    combo_source.pack(pady=5)

    # مقصد

    Label(
        reservation_window,
        text="مقصد",
        bg="lightblue",
        font=("Arial",12)
    ).pack(pady=5)

    combo_destination = ttk.Combobox(
        reservation_window,
        values=city_list,
        state="readonly"
    )
    combo_destination.pack(pady=5)

    # تاریخ سفر

    Label(
        reservation_window,
        text="تاریخ سفر",
        bg="lightblue",
        font=("Arial",12)
    ).pack(pady=5)

    entry_date = Entry(reservation_window)
    entry_date.pack(pady=5)

    # تعداد مسافر

    Label(
        reservation_window,
        text="تعداد مسافر",
        bg="lightblue",
        font=("Arial",12)
    ).pack(pady=5)

    entry_passengers = Entry(reservation_window)
    entry_passengers.pack(pady=5)

    # دکمه ثبت

    Button(
        reservation_window,
        text="ثبت رزرو",
        bg="green",
        fg="white",
        command=save
    ).pack(pady=20)




    root.mainloop()