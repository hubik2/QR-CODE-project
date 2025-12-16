import qrcode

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
img = qr.make_image(fill_color = 'black', back_color = 'white')

#name
img.save('youtube_qr.png')