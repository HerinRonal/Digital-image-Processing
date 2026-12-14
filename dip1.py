import cv2

citra = cv2.imread("gambar.jpg")

cv2.imshow("Gambar warna", citra)
cv2.waitKey(0)
cv2.destroyAllWindows()