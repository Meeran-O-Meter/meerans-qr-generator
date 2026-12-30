import qrcode

website_link = "https://crossroads.hackclub.com/home"
qr = qrcode.QRCode(version=1, box_size=5, border=2)
qr.add_data(website_link)
qr.make(fit=True)
final_img = qr.make_image(fill_color = "green", back_color = "white")
final_img.save("qr_code.png")