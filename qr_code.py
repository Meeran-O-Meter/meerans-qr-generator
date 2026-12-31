import qrcode
import tkinter
from tkinter import ttk
from PIL import Image, ImageTk

# The logic parttt

#Getting the link
def get_link():
    return user_link.get().strip()
    
def create_qr(): 
    website_link = get_link()
    qr = qrcode.QRCode(version=1, box_size=5, border=2)
    qr.add_data(website_link)
    qr.make(fit=True)
    final_img = qr.make_image(fill_color = "black", back_color = "white")
    final_img.save("qr_code.png")
    print("QrCode has been generated under qr_code.png!")



# The pretty part
main_window = tkinter.Tk()
main_window.geometry("500x350")

title = ttk.Label(
    master = main_window,
    padding = '0 25',
    text = "Meeran's QR Code Generator", 
    font = 'Helvetica 24 bold'
    )
title.pack()

# User input area
outer_frame = ttk.Frame(master = main_window)
user_link = tkinter.Entry(master = outer_frame)
create_button = ttk.Button(master = outer_frame, text = "Create", command = create_qr)
user_link.pack(side = "left", padx = 5)
create_button.pack(side = "left", pady = 5)
outer_frame.pack()

main_window.mainloop()

