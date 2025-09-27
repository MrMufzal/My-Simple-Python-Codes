import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("I proposed you.")
window.geometry("400x250")
window.config(bg="white")

## Typing effect setup
full_text = "WILL YOU MARRY ME??!!"
current_index = 0

# Label for animated text
message_label = tk.Label(window, text="", font=("Arial", 16), bg="white")
message_label.pack(pady=20)

## Typing animation function
def animate_text():
    global current_index
    if current_index <= len(full_text):
        message_label.config(text=full_text[:current_index])
        current_index += 1
        window.after(100, animate_text)

## "Yes" button click effect
def on_button1_click():
    flicker_button(button1, ["pink", "lightblue", "white"], 0)
    messagebox.showinfo("YAY!!!", "WE'RE SO GETTING MARRIED!!!")

## Flicker animation
def flicker_button(button, colors, index):
    if index < len(colors):
        button.config(bg=colors[index])
        window.after(150, lambda: flicker_button(button, colors, index + 1))
    else:
        button.config(bg="SystemButtonFace")  # reset

## "No" button click effect
def on_button2_click():
    shake_button(button2, 0)
    messagebox.showinfo("*Sobs*", "You're so mean!")

## Shake animation
def shake_button(button, count):
    x_offset = -5 if count % 2 == 0 else 5
    new_x = original_x2 + x_offset
    button.place(x=new_x, y=button_y)
    if count < 10:
        window.after(50, lambda: shake_button(button, count + 1))
    else:
        button.place(x=original_x2, y=button_y)

## Button coordinates (used for placement and shake)
button_y = 130
original_x1 = 80
original_x2 = 200

## Create buttons and use place() for exact positioning
button1 = tk.Button(window, text="Yes, please", command=on_button1_click)
button1.place(x=original_x1, y=button_y)

button2 = tk.Button(window, text="I'd rather die.", command=on_button2_click)
button2.place(x=original_x2, y=button_y)

## Start typing animation
animate_text()

window.mainloop()
