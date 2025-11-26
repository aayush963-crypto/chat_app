import socket
import threading
import tkinter as tk
from tkinter import scrolledtext

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 5001))

window = tk.Tk()
window.title("Chat App")

chat_box = scrolledtext.ScrolledText(window)
chat_box.pack()

msg_entry = tk.Entry(window, width=60)
msg_entry.pack()

def send_msg():
    msg = msg_entry.get()
    client.send(msg.encode())
    msg_entry.delete(0, tk.END)

send_btn = tk.Button(window, text="Send", command=send_msg)
send_btn.pack()

def receive():
    while True:
        try:
            msg = client.recv(1024).decode()
            chat_box.insert(tk.END, msg + "\n")
        except:
            break

thread = threading.Thread(target=receive)
thread.daemon = True
thread.start()

window.mainloop()
