
import cv2

# Membaca gambar
gambar = cv2.imread("DIP_Gebap/objek.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
    exit()

# Mengubah ke grayscale
gray = cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)

# Mengurangi noise
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Thresholding otomatis
_, threshold = cv2.threshold(
    blur, 0, 255,
    cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
)

# Mencari kontur
contours, _ = cv2.findContours(
    threshold,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_NONE
)

if len(contours) == 0:
    print("Kontur tidak ditemukan!")
    exit()

# Mengambil kontur terbesar
kontur = max(contours, key=cv2.contourArea)

# Menghitung epsilon
epsilon = 0.01 * cv2.arcLength(kontur, True)

# Menyederhanakan kontur
approx = cv2.approxPolyDP(
    kontur, epsilon, True
)

# Membuat gambar hasil
hasil = gambar.copy()

# Kontur asli warna biru
cv2.drawContours(
    hasil, [kontur], -1, (255, 0, 0), 2
)

# Hasil polygon warna merah
cv2.polylines(
    hasil, [approx], True, (0, 0, 255), 3
)

# Menampilkan hasil
print("HASIL POLYGONAL APPROXIMATION")
print("--------------------------------")
print("Jumlah titik kontur asli:", len(kontur))
print("Jumlah titik setelah penyederhanaan:", len(approx))

# Menampilkan gambar
cv2.imshow("DIP_Gebap/Gambar Asli", gambar)
cv2.imshow("DIP_Gebap/Thresholding", threshold)
cv2.imshow("DIP_Gebap/Polygonal Approximation", hasil)

# Menyimpan gambar
cv2.imwrite("DIP_Gebap/hasil_polygonal.jpg", hasil)

cv2.waitKey(0)
cv2.destroyAllWindows()
