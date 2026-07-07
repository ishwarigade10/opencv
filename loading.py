import cv2
image=cv2.imread("kanhaji.jpg")

if image is None:
    print("Error Image not found")
else:
    print("Image load Successfullyy")