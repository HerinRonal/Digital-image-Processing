import cv2
import numpy as np

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    tinggi, lebar = gambar.shape[:2]

    # Matriks translasi
    M = np.float32([
        [1, 0, 100],
        [0, 1, 50]
    ])

    hasil = cv2.warpAffine(
        gambar, M, (lebar, tinggi)
    )

    cv2.imshow("Citra Asli", gambar)
    cv2.imshow("Hasil Translasi", hasil)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
