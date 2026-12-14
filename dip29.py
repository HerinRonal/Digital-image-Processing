import cv2
import matplotlib.pyplot as plt

# Membaca citra
gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    # Mengubah citra menjadi grayscale
    grayscale = cv2.cvtColor(
        gambar, cv2.COLOR_BGR2GRAY
    )

    # Menyiapkan histogram 256 intensitas
    histogram = [0] * 256

    # Mengambil ukuran citra
    tinggi, lebar = grayscale.shape

    # Menghitung histogram secara manual
    for y in range(tinggi):
        for x in range(lebar):
            intensitas = int(grayscale[y, x])
            histogram[intensitas] += 1

    # Menampilkan citra grayscale
    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    plt.imshow(grayscale, cmap="gray")
    plt.title("Citra Grayscale")
    plt.axis("off")

    # Menampilkan histogram
    plt.subplot(1, 2, 2)
    plt.plot(range(256), histogram)
    plt.title("Histogram Manual")
    plt.xlabel("Intensitas Piksel")
    plt.ylabel("Jumlah Piksel")
    plt.xlim([0, 255])

    plt.tight_layout()
    plt.show()

    # Menampilkan jumlah seluruh piksel
    print("Ukuran citra:", tinggi, "x", lebar)
    print("Jumlah seluruh piksel:", sum(histogram))