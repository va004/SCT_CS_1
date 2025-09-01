import tkinter as tk
from tkinter import messagebox

def caesar_cipher(text, shift, mode="encrypt"):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            if mode == "encrypt":
                result += chr((ord(char) - base + shift) % 26 + base)
            else:
                result += chr((ord(char) - base - shift) % 26 + base)
        else:
            result += char
    return result

def encrypt_text():
    try:
        shift = int(shift_entry.get())
        message = message_entry.get("1.0", tk.END).strip()
        encrypted = caesar_cipher(message, shift, mode="encrypt")
        output_entry.delete("1.0", tk.END)
        output_entry.insert(tk.END, encrypted)
    except ValueError:
        messagebox.showerror("Invalid Input", "Shift value must be an integer.")

def decrypt_text():
    try:
        shift = int(shift_entry.get())
        message = message_entry.get("1.0", tk.END).strip()
        decrypted = caesar_cipher(message, shift, mode="decrypt")
        output_entry.delete("1.0", tk.END)
        output_entry.insert(tk.END, decrypted)
    except ValueError:
        messagebox.showerror("Invalid Input", "Shift value must be an integer.")


root = tk.Tk()
root.title("Caesar Cipher")
root.geometry("500x500")
root.config(bg="#1e1e2f")  


frame = tk.Frame(root, bg="#2c2c3e", padx=20, pady=20, relief="ridge", bd=4)
frame.place(relx=0.5, rely=0.5, anchor="center")


title = tk.Label(frame, text="🔐 Caesar Cipher 🔐", font=("Arial", 18, "bold"), fg="white", bg="#2c2c3e")
title.pack(pady=15)


tk.Label(frame, text="Enter your message:", fg="white", bg="#2c2c3e", font=("Arial", 12)).pack()
message_entry = tk.Text(frame, height=5, width=50, font=("Courier", 11))
message_entry.pack(pady=8)


tk.Label(frame, text="Enter shift value:", fg="white", bg="#2c2c3e", font=("Arial", 12)).pack()
shift_entry = tk.Entry(frame, width=15, font=("Arial", 12), justify="center")
shift_entry.pack(pady=8)


button_style = {"font": ("Arial", 12, "bold"), "relief": "flat", "bd": 3, "width": 15, "pady": 5}

encrypt_btn = tk.Button(frame, text="Encrypt", bg="#4CAF50", fg="white", command=encrypt_text, **button_style)
encrypt_btn.pack(pady=6)

decrypt_btn = tk.Button(frame, text="Decrypt", bg="#2196F3", fg="white", command=decrypt_text, **button_style)
decrypt_btn.pack(pady=6)


tk.Label(frame, text="Result:", fg="white", bg="#2c2c3e", font=("Arial", 12)).pack(pady=5)
output_entry = tk.Text(frame, height=6, width=50, font=("Courier", 11), bg="#121212", fg="lightgreen")
output_entry.pack(pady=8)


root.mainloop()
