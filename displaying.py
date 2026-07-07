import cv2
image=cv2.imread("kanhaji.jpg")
if image is not None:
    cv2.imshow("Image Showing",image) #open window
    cv2.waitKey(0)                     #wait for key
    cv2.destroyAllWindows()             #closes window
else:
    print("Image loaded successfully")
