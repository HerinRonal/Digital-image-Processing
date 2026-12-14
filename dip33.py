# SITI MADINAH L

import cv2

# Membaca citra
gambar = cv2.imread("gambar.jpg")

# Mengubah citra menjadi grayscale
gray = cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)

# Pendeteksian tepi Sobel arah X
sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)

# Pendeteksian tepi Sobel arah Y
sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)

# Mengubah hasil menjadi nilai absolut
sobel_x = cv2.convertScaleAbs(sobel_x)
sobel_y = cv2.convertScaleAbs(sobel_y)

# Menggabungkan hasil Sobel X dan Sobel Y
sobel = cv2.addWeighted(sobel_x, 0.5, sobel_y, 0.5, 0)

# Menampilkan hasil
cv2.imshow("Citra Asli", gambar)
cv2.imshow("Sobel X", sobel_x)
cv2.imshow("Sobel Y", sobel_y)
cv2.imshow("Sobel Gabungan", sobel)

cv2.waitKey(0)
cv2.destroyAllWindows()