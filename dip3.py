import cv2

citra = cv2.imread("gambar.jpg")

gray = cv2.cvtColor(citra, cv2.COLOR_BGR2GRAY)

biner = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)[1]

cv2.imshow("Gambar Biner", biner)
cv2.waitKey(0)
cv2.destroyAllWindows()
