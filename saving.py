import cv2
image=cv2.imread("kanhaji.jpg")
if image is not None:
    success=cv2.imwrite("o_python.jpg",image)
    if success:
        print("Image successfully saved as 'o_python.jpg'")
    else:
        print("failed to save an image")
else:
    print("error:could not load image")