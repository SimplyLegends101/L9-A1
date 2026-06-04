import cv2 
import matplotlib.pyplot as plt 

image_path = 'example.jpg' 
image = cv2.imread(image_path)

image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

height, width, _ = image_rgb.shape

rectl_width, rectl_height = 150, 150
top_left1 = (20, 20)
bottom_right1 = (top_left1[0] + rectl_width, top_left1[1] + rectl_height)
cv2.rectangle(image_rgb, top_left1, bottom_right1, (0, 255, 255 ),  3)



rect2_width, rect2_height = 250, 150
top_left2 = (width - rect2_width - 20, height - rect2_height - 20)
bottom_right2 = ()

center1_ = top_left1[0] + rect1_width //2


