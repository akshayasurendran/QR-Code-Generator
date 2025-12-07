import qrcode
import image
qr=qrcode.QRCode(
    version=15,
    box_size=10,
    border=5)
data="https://youtu.be/G3e-cpL7ofc?si=vIi2h00xW_ZMXfmo"
qr.add_data(data)
qr.make(fit = True)
img=qr.make_image(fill="black",back_color="white")
img.save("test.png")

