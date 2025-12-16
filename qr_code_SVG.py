import qrcode
import qrcode.image.svg
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import CircleModuleDrawer

#showcase for link
website_link = 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'

#instance
qr = qrcode.QRCode(
        version= 1, 
        box_size= 10,
        border= 5
        )

#the data for QR code
qr.add_data(website_link)
qr.make()

#save this QR code
img = qr.make_image(
        image_factory=StyledPilImage,
        module_drawer=CircleModuleDrawer(),
        fill_color='yellow',
        back_color='white'
)

#name
img.save('youtube_qr_circle.png')