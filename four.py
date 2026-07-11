from tkinter import *
window = Tk()
window.title("first application")
window.geometry("400x500")
#w=window.winfo_screenwidth()
#h=window.winfo_screenwidth()
#print(w,h)
#window.geometry(f'{w}x{h}+0+0')
window.resizable(width=False,height=True)
label_hello=Label(window,text="hello World!",foreground='green',background='yellow',font=('Tahoma',16))
label_hello.pack()

label_iran=Label(window,text="iran",foreground='green',background='gray',font=('Tahoma',16))
label_iran.pack()
def btn_push():
    print("click!")
btn=Button(window,text="click me!",command=btn_push)
btn.pack()

window.mainloop()
