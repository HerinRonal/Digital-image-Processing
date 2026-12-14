import cv2
import numpy as np

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gagal memuat gambar.")
else:
    # Mengubah kecerahan 
    terang = cv2.convertScaleAbs(gambar, alpha=1, beta=60)  
    gelap = cv2.convertScaleAbs(gambar, alpha=1, beta=-60)

    cv2.imshow("citra asli", gambar)
    cv2.imshow("citra lebih terang", terang)
    cv2.imshow("citra lebih gelap", gelap)

    cv2.moveWindow("citra asli", 20, 50)
    cv2.moveWindow("citra lebih terang", 440, 50)
    cv2.moveWindow("citra lebih gelap", 860, 50)

    cv2.waitKey(0)
    cv2.destroyAllWindows()