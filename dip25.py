import cv2
import numpy as np

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("gambar tidak ditemukan")
else:
    kernel = np.array([[0, -1, 0], [-1, 5.5, -1], [0, -1, 0]])

    sharperned = cv2.filter2D(gambar, -1, kernel)

    cv2.imshow("Original", gambar)
    cv2.imshow("sharpened", sharperned)

    cv2.waitKey(0)
    cv2.destroyAllWindows()