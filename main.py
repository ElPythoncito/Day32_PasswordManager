# ---------------------------------------------- EL PYTHONCITO XD 🔒🐍🐍🐍🐍!!!!!
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip

FONT_NAME = "Courier"


# ---------------------------------------------- FUNCTIONS
def create_password():
    """This function create a random password 🔒."""
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v',
               'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q',
               'R',
               'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '+']

    nr_letters = randint(8, 10)
    nr_symbols = randint(2, 4)
    nr_numbers = randint(2, 4)

    password_list = [choice(letters) for letter in range(nr_letters)]
    password_list += [choice(symbols) for symbol in range(nr_symbols)]
    password_list += [choice(letters) for number in range(nr_numbers)]

    shuffle(password_list)

    password = ""
    for char in password_list:
        password += char

    password_entry.delete(0, END)
    password_entry.insert(0, password)
    pyperclip.copy(password)


def save_password():
    """This function save the password in data.txt"""
    website = website_entry.get()
    email = email_username_entry.get()
    password = password_entry.get()

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Sorry!!!", message="Please don't forget any field.")
    else:
        ok = messagebox.askokcancel(title="Save password.",
                                    message=f"Website: {website}\n"
                                            f"Email: {email}\n"
                                            f"Password: {password}\n\n"
                                            f"Is it correct?🤔")
        if ok:
            with open("data.txt", mode="a") as file:
                file.write(f"{website} | {email} | {password}\n")

                website_entry.delete(0, END)
                password_entry.delete(0, END)

    website_entry.focus()


# ---------------------------------------------- GUI
window = Tk()
window.title("Password manager")
window.iconbitmap("snake.ico")
window.config(padx=40, pady=40)
window.geometry("+500+150")

# ----------------- Canvas
canvas = Canvas(width=256, height=256)
logo_img = PhotoImage(file="./logo.png")
canvas.create_image(135, 130, image=logo_img)
canvas.grid(column=0, row=1, sticky="n", columnspan=3)

# ----------------- Labels
website_label = Label(text="Website:")
website_label.config(font=(FONT_NAME, 12))
website_label.grid(column=0, row=2, sticky="e")

email_username_label = Label(text="Email/Username:")
email_username_label.config(font=(FONT_NAME, 12))
email_username_label.grid(column=0, row=3, sticky="e")

password_label = Label(text="Password:")
password_label.config(font=(FONT_NAME, 12))
password_label.grid(column=0, row=4, sticky="e")

name = Label(text="EL PYTHONCITO XD 🐍!!!!")
name.config(font=(FONT_NAME, 15, "bold"), fg="lime")
name.grid(column=0, row=0, sticky="n", columnspan=3)

# ------------------ Entries
website_entry = Entry()
website_entry.config(width=32, font=(FONT_NAME, 12))
website_entry.grid(column=1, row=2, sticky="w", columnspan=2)
website_entry.focus()

email_username_entry = Entry()
email_username_entry.config(width=32, font=(FONT_NAME, 12))
email_username_entry.grid(column=1, row=3, sticky="w", columnspan=2)
email_username_entry.insert(0, "example@gmail.com")

password_entry = Entry()
password_entry.config(width=20, font=(FONT_NAME, 12))
password_entry.grid(column=1, row=4, sticky="w")

# ------------------- Buttons
g_password_button = ttk.Button(text="Generate Password", command=create_password)
g_password_button.grid(column=2, row=4, sticky="e")

add_button = ttk.Button(text="Add", command=save_password)
add_button.config(width=53)
add_button.grid(column=1, row=5, columnspan=2, sticky="w")

# ---------------------------
window.mainloop()
