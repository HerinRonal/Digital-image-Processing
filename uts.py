import cv2
import numpy as np

img = cv2.imread("gambar.jpg")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Langkah 1: Mengurangi kecerahan sebesar 60
gelap = gray - 60

# Langkah 2: Peregangan kontras linear
r_min = np.min(gelap)
r_max = np.max(gelap)
hasil = (gelap - r_min) * 255 / (r_max - r_min)
cv2.imshow("Hasil Akhir", hasil)
cv2.waitKey(0)