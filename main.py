#importing image module from PIL package
from PIL import Image 

#setting the dimensions of the image
WIDTH = 1080
HEIGHT = 1920

#creating new image
canvas = Image.new("RGB", (WIDTH, HEIGHT), (0, 0,0))

#Displaying the image file
canvas.show()

#saving the image file
canvas.save("stage1_canvas.png")

print("Canvas created successfully!")
print("Dimensions: ", canvas.size)