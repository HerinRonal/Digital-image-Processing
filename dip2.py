import cv2

citra = cv2.imread("gambar.jpg")

gray = cv2.cvtColor(citra, cv2.COLOR_BGR2GRAY)

cv2.imshow("Gambar Grayscale", gray)
cv2.waitKey(0)
cv2.destroyAllWindows()