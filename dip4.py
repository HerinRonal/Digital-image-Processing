import cv2

citra = cv2.imread("gambar.jpg")

blur = cv2.GaussianBlur(citra, (91, 91), 0)

cv2.imshow("Gambar Blur", blur)
cv2.waitKey(0)
cv2.destroyAllWindows()
