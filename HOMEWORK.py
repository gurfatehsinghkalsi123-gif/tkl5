from tkinter import *
import tkinter as tk

root = tk.Tk()
root.title("Length Converter App")
root.geometry("400x400")
root.configure(bg="#f2f2f2")


def check_strength():
    password = entry.get()
    length = len(password)

    if length <= 5:
        result_label.config(text="Weak", fg="red")
    elif 6 <= length <= 8:
        result_label.config(text="Medium", fg="yellow")
    elif 9 <= length <= 12:
        result_label.config(text="Strong", fg="light green")
    else:
        result_label.config(text="Very Strong", fg="dark green")


title_label = tk.Label(
    root,
    text="Password Strength Checker",
    font=("Arial", 16, "bold"),
    bg="#f2f2f2"
)
title_label.pack(pady=20)


entry_label = tk.Label(
    root,
    text="Enter Password:",
    font=("Arial", 12),
    bg="#f2f2f2"
)
entry_label.pack(pady=5)


entry = tk.Entry(
    root,
    font=("Arial", 12),
    show="*",
    width=25
)
entry.pack(pady=10)


check_button = tk.Button(
    root,
    text="Check Strength",
    font=("Arial", 12),
    bg="#4CAF50",
    fg="white",
    command=check_strength
)
check_button.pack(pady=15)


result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold"),
    bg="#f2f2f2"
)
result_label.pack(pady=20)


root.mainloop()
