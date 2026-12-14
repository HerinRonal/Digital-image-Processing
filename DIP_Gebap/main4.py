
import cv2

# Membaca gambar
gambar = cv2.imread("DIP_Gebap/objek.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
    exit()

# Mengubah gambar menjadi grayscale
gray = cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)

# Thresholding untuk memisahkan objek
_, threshold = cv2.threshold(
    gray, 0, 255,
    cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
)

# Mencari kontur objek
contours, hierarchy = cv2.findContours(
    threshold,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

if len(contours) == 0:
    print("Objek tidak ditemukan!")
    exit()

# Mengambil kontur terbesar
kontur = max(contours, key=cv2.contourArea)

# Menghitung luas objek
luas = cv2.contourArea(kontur)

# Menghitung keliling objek
keliling = cv2.arcLength(kontur, True)

# Menggambar kontur pada gambar
hasil = gambar.copy()

cv2.drawContours(
    hasil,
    [kontur],
    -1,
    (0, 255, 0),
    3
)

# Menampilkan hasil perhitungan
print("HASIL PENGUKURAN OBJEK")
print("----------------------")
print("Luas objek     :", luas, "piksel persegi")
print("Keliling objek :", keliling, "piksel")

# Menampilkan hasil
cv2.imshow("Gambar Asli", gambar)
cv2.imshow("Grayscale", gray)
cv2.imshow("Thresholding", threshold)
cv2.imshow("Hasil Pengukuran", hasil)

# Menyimpan hasil
cv2.imwrite("DIP_Gebap/hasil_pengukuran.jpg", hasil)

cv2.waitKey(0)
cv2.destroyAllWindows()
