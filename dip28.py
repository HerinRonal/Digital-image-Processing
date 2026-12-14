import cv2
import numpy as np

# Membaca citra dalam grayscale
gambar = cv2.imread( "gambar.jpg", cv2.IMREAD_GRAYSCALE)

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    # Menghitung Transformasi Fourier 2D
    fourier = np.fft.fft2(gambar)

    # Memindahkan frekuensi rendah ke tengah
    fourier_tengah = np.fft.fftshift(fourier)

    # Menghitung spektrum magnitudo
    magnitudo = np.abs(fourier_tengah)

    # Mengubah skala agar mudah ditampilkan
    spektrum = 20 * np.log1p(magnitudo)

    # Normalisasi ke rentang 0-255
    spektrum = cv2.normalize(
        spektrum, None, 0, 255,
        cv2.NORM_MINMAX
    )

    spektrum = spektrum.astype(np.uint8)

    # Menampilkan hasil
    cv2.imshow("Citra Grayscale", gambar)
    cv2.imshow("Spektrum Fourier", spektrum)

    cv2.waitKey(0)
    cv2.destroyAllWindows()