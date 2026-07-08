import cv2
image=cv2.imread("kanhaji.jpg")
if image is not None:
    h,w,c=image.shape
    print(f"image loaded:\nHeight:{h}\nwidth:{w}\nChannels:{c}")
else:
    print("Could not load image")