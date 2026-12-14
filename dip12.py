import cv2
import numpy as np

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    rata_rata = np.mean(gambar)

    print("Rata-rata intensitas citra:", rata_rata)

    if rata_rata < 128:
        print("Citra cenderung gelap")
    else:
        print("Citra cenderung terang")
