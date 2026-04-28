# import qrcode

# url = "https://www.linkedin.com/in/palanivel-m-7329a5338"
# img = qrcode.make(url)
# img.save("linkedin_qr.png")

import qrcode

qr = qrcode.QRCode()
qr.add_data("https://www.linkedin.com/in/palanivel-m-7329a5338")
qr.make()

qr.print_ascii()