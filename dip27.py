# SITI MADINAH L
# Konvolusi Dua Dimensi

import cv2
import numpy as np

# Membaca citra
gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    # Membuat kernel rata-rata 3 x 3
    kernel = np.ones((7, 7), np.float32) / 49

    # Melakukan konvolusi
    hasil = cv2.filter2D(
        gambar, -1, kernel
    )

    # Menampilkan citra
    cv2.imshow("Citra Asli", gambar)
    cv2.imshow("Hasil Konvolusi", hasil)

    cv2.waitKey(0)
    cv2.destroyAllWindows()