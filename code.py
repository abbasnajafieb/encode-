from PIL import Image
barco = Image.open("soor.jpg")
jomle = input("ye jomle vared kon:   ")
pixel = []
i = 0
for i , j in enumerate(jomle):
    barco.putpixel((i, 0), (ord(j), 0, 0))
    print(j,ord(j))

#خروجی عکس رمز دار
barco.save(f"barco({jomle[1]}).png")
