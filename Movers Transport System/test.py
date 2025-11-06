from PIL import Image 


im=Image.open("data/lorry.jpg")
x,y=im.size

xx=int((x-y)/2)

im=im.crop((xx,0,x-xx,y))

im=im.resize((200,200))
im.save("data/lorry.png")