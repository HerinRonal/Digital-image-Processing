# SITI MADINAH L

import cv2
from librosa import cite
import numpy as np

# Membaca citra
gambar = cv2.imread("gambar.jpg")

# Mengubah citra menjadi grayscale
gray = cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)

# Kernel Kirsch arah Utara
N = np.array([
    [ 5,  5,  5],
    [-3,  0, -3],
    [-3, -3, -3]
])

# Kernel Kirsch arah Timur Laut
NE = np.array([
    [-3,  5,  5],
    [-3,  0,  5],
    [-3, -3, -3]
])

# Kernel Kirsch arah Timur
E = np.array([
    [-3, -3,  5],
    [-3,  0,  5],
    [-3, -3,  5]
])

# Kernel Kirsch arah Tenggara
SE = np.array([
    [-3, -3, -3],
    [-3,  0,  5],
    [-3,  5,  5]
])

# Kernel Kirsch arah Selatan
S = np.array([
    [-3, -3, -3],
    [-3,  0, -3],
    [ 5,  5,  5]
])

# Kernel Kirsch arah Barat Daya
SW = np.array([
    [-3, -3, -3],
    [ 5,  0, -3],
    [ 5,  5, -3]
])

# Kernel Kirsch arah Barat
W = np.array([
    [ 5, -3, -3],
    [ 5,  0, -3],
    [ 5, -3, -3]
])

# Kernel Kirsch arah Barat Laut
NW = np.array([
    [ 5,  5, -3],
    [ 5,  0, -3],
    [-3, -3, -3]
])

# Melakukan konvolusi pada setiap arah
r_n  = cv2.filter2D(gray, cv2.CV_32F, N)
r_ne = cv2.filter2D(gray, cv2.CV_32F, NE)
r_e  = cv2.filter2D(gray, cv2.CV_32F, E)
r_se = cv2.filter2D(gray, cv2.CV_32F, SE)
r_s  = cv2.filter2D(gray, cv2.CV_32F, S)
r_sw = cv2.filter2D(gray, cv2.CV_32F, SW)
r_w  = cv2.filter2D(gray, cv2.CV_32F, W)
r_nw = cv2.filter2D(gray, cv2.CV_32F, NW)

# Mengambil nilai absolut dari setiap respons
r_n  = np.abs(r_n)
r_ne = np.abs(r_ne)
r_e  = np.abs(r_e)
r_se = np.abs(r_se)
r_s  = np.abs(r_s)
r_sw = np.abs(r_sw)
r_w  = np.abs(r_w)
r_nw = np.abs(r_nw)

# Menggabungkan seluruh respons
hasil = np.maximum.reduce([
    r_n,
    r_ne,
    r_e,
    r_se,
    r_s,
    r_sw,
    r_w,
    r_nw
])

# Mengubah hasil ke format uint8
hasil = cv2.convertScaleAbs(hasil)

# Menampilkan hasil
cv2.imshow("Citra Asli", gambar)
cv2.imshow("Grayscale", gray)
cv2.imshow("Kirsch Edge Detection", hasil)

cv2.waitKey(0)
cv2.destroyAllWindows()[cite: 3]