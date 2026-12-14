# SITI MADINAH L

import cv2
from librosa import cite

# Membaca citra
gambar = cv2.imread("gambar.jpg")

# Mengubah citra menjadi grayscale
gray = cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)

# Mengurangi noise menggunakan Gaussian Blur
blur = cv2.GaussianBlur(gray, (3, 3), 0)

# Pendeteksian tepi menggunakan Laplacian
laplacian = cv2.Laplacian(blur, cv2.CV_64F)

# Mengubah hasil menjadi nilai absolut
laplacian = cv2.convertScaleAbs(laplacian)

# Menampilkan hasil
cv2.imshow("Citra Asli", gambar)
cv2.imshow("Grayscale", gray)
cv2.imshow("Gaussian Blur", blur)
cv2.imshow("Laplacian", laplacian)

cv2.waitKey(0)
cv2.destroyAllWindows()[cite: 2]