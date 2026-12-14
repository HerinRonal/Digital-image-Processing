
import cv2
import numpy as np

# Membaca gambar
gambar = cv2.imread("DIP_Gebap/objek.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
    exit()

# Mengubah gambar menjadi grayscale
gray = cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)

# Mengurangi noise
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Thresholding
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

# Mengambil koordinat kontur
points = kontur[:, 0, :].astype(float)

# Menghitung jarak antar titik
distances = np.sqrt(
    np.sum(np.diff(points, axis=0) ** 2, axis=1)
)

# Menghitung panjang kumulatif
cumulative = np.insert(np.cumsum(distances), 0, 0)

# Mengambil 256 titik secara merata
N = 256
positions = np.linspace(0, cumulative[-1], N)

x = np.interp(positions, cumulative, points[:, 0])
y = np.interp(positions, cumulative, points[:, 1])

# Mengubah koordinat menjadi bilangan kompleks
z = x + 1j * y

# Melakukan Discrete Fourier Transform
fourier = np.fft.fft(z)

# Menampilkan koefisien Fourier
print("HASIL FOURIER DESCRIPTORS")
print("--------------------------------")
print("Jumlah titik kontur:", len(points))
print("Jumlah sampel Fourier:", N)

print("\n10 Koefisien Fourier pertama:")

for i in range(10):
    print(
        f"Koefisien {i}: "
        f"{abs(fourier[i]):.2f}"
    )

# Mengambil beberapa frekuensi
harmonics = 10

fourier_filtered = np.zeros_like(fourier)

fourier_filtered[:harmonics + 1] = (
    fourier[:harmonics + 1]
)

fourier_filtered[-harmonics:] = (
    fourier[-harmonics:]
)

# Rekonstruksi bentuk menggunakan IDFT
reconstructed = np.fft.ifft(fourier_filtered)

# Mengubah kembali menjadi koordinat
reconstructed_points = np.column_stack((
    reconstructed.real,
    reconstructed.imag
))

reconstructed_points = np.round(
    reconstructed_points
).astype(np.int32)

# Membuat gambar hasil
hasil = gambar.copy()

# Menggambar kontur asli (biru)
cv2.drawContours(
    hasil,
    [kontur],
    -1,
    (255, 0, 0),
    2
)

# Menggambar hasil rekonstruksi (merah)
cv2.polylines(
    hasil,
    [reconstructed_points.reshape(-1, 1, 2)],
    True,
    (0, 0, 255),
    2
)

print("\nJumlah harmonik yang digunakan:", harmonics)
print("Rekonstruksi Fourier berhasil!")

# Menyimpan hasil
cv2.imwrite("DIP_Gebap/hasil_fourier.jpg", hasil)

# Menampilkan gambar
cv2.imshow("DIP_Gebap/Gambar Asli", gambar)
cv2.imshow("DIP_Gebap/Thresholding", threshold)
cv2.imshow("DIP_Gebap/Fourier Descriptors", hasil)

cv2.waitKey(0)
cv2.destroyAllWindows()
