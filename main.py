from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

# main window
root = Tk()
root.title('Denomination Counter')
root.configure(bg='light blue')
root.geometry('650x400')
root.resizable(False, False)

# load image
upload = Image.open("app.jpg")
upload = upload.resize((300, 200))
imagefile = ImageTk.PhotoImage(upload)

img_label = Label(root, image=imagefile, bg='light blue')
img_label.place(relx=0.5, y=80, anchor=CENTER)

# welcome label
label1 = Label(
    root,
    text='hey user, welcome to cash tally app',
    bg='light blue',
    font=('Arial', 12, 'bold')
)
label1.place(relx=0.5, y=200, anchor=CENTER)

# button function
def msg():
    msgbox = messagebox.showinfo(
        'Alert',
        'do you want to calculate the denomination count?'
    )
    if msgbox == 'ok':
        topwin()

# start button
button1 = Button(
    root,
    text="Let's get started!",
    command=msg,
    bg='brown',
    fg='white',
    font=('Arial', 10, 'bold')
)
button1.place(relx=0.5, y=260, anchor=CENTER)

# second window
def topwin():
    top = Toplevel(root)
    top.title("Denomination Calculator")
    top.configure(bg='light grey')
    top.geometry("600x450")
    top.resizable(False, False)

    label = Label(top, text="Enter total amount", bg='light grey')
    label.place(x=230, y=40)

    entry = Entry(top)
    entry.place(x=220, y=70)

    def calculater():
        try:
            amount = int(entry.get())

            note2000 = amount // 2000
            amount %= 2000
            note500 = amount // 500
            amount %= 500
            note100 = amount // 100

            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)

            t1.insert(END, note2000)
            t2.insert(END, note500)
            t3.insert(END, note100)

        except ValueError:
            messagebox.showerror("Error", "please enter a valid number")

    btn = Button(top, text='Calculate', command=calculater, bg='brown', fg='white')
    btn.place(x=240, y=110)

    lbl = Label(
        top,
        text="Here are number of notes for each denomination",
        bg='light grey'
    )
    lbl.place(x=150, y=160)

    l1 = Label(top, text='2000', bg='light grey')
    l2 = Label(top, text='500', bg='light grey')
    l3 = Label(top, text='100', bg='light grey')

    l1.place(x=180, y=200)
    l2.place(x=180, y=230)
    l3.place(x=180, y=260)

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)

    t1.place(x=260, y=200)
    t2.place(x=260, y=230)
    t3.place(x=260, y=260)

root.mainloop()
