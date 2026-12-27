import cv2
image = cv2.imread("photo.jpg")
cv2.imshow("my first image",image)
cv2.waitKey(0)
cv2.destroyWindow