import qrcode
from tkinter import *
from tkinter import ttk

# The pretty part
main_window = Tk()
main_window.geometry("500x350")
main_window.mainloop()


# The logic partttt
website_link = input("Please enter link: ")
qr = qrcode.QRCode(version=1, box_size=5, border=2)
qr.add_data(website_link)
qr.make(fit=True)
final_img = qr.make_image(fill_color = "green", back_color = "white")
final_img.save("qr_code.png")
