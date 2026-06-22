import qrcode
import qrcode.constants
from PIL import Image as PILImage  

import qrcode
data = input("Enter the text or URL to generate QR Code for: ").strip()
filename = input("Enter the filename to save the QR Code (with .png extension): ").strip()

qr = qrcode.QRCode(box_size=20, border=5, error_correction=qrcode.constants.ERROR_CORRECT_H)
qr.add_data(data)
qr.make(fit=True)
image = qr.make_image(fill_color="pink", back_color="black").convert("RGBA")
logo=input("Do you want to add a Logo to the QR Code? (yes/no):").strip().lower()
if logo =="yes":
    logo_path=input("Enter the path to the Logo image (with .png extension):").strip()
    # Open and resize logo
    logo = PILImage.open(logo_path).convert("RGBA")
    qr_width, qr_height = image.size
    logo_size = qr_width // 4  # logo takes up 1/4 of QR code
    logo = logo.resize((logo_size, logo_size))
    # Paste logo in the center
    pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
    image.paste(logo, pos, mask=logo)
    image.save(filename)
    print(f"QR Code with logo saved as {filename}")

else:
    qr=qrcode.QRCode(box_size=20,border=5)
    qr.add_data(data)
    image = qr.make_image(fill_color="pink",back_color="black")
    image.save(filename)
    print(f"QR Code generated and saved as {filename}")