import cv2
import numpy as np

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gagal memuat gambar.")
else:
    # Mengubah gambar menjadi grayscale
    gray = cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)

    # Membatasi ukuran awal 
    gray = cv2.resize(gray, (300, 400))
    # Samppling: mengecilkan resolusi gambar
    # kemudia memperbesar kembali ke ukuran semula
    kecil = cv2.resize(gray, (100, 75), interpolation=cv2.INTER_LINEAR)
    sampling = cv2.resize(kecil, (300, 400), interpolation=cv2.INTER_LINEAR)

    # Kuantitas: mengurangi tingkat keabuan 
    # menjadi 4 tinkgkat keabuan
    kuantisasi = np.floor_divide(gray, 64) * 64

    # Menampilkan hasil
    cv2.imshow("Gambar Asli", gray)
    cv2.imshow("Sampling", sampling)
    cv2.imshow("Kuantisasi", kuantisasi)
    cv2.moveWindow("Gambar Asli", 20, 50)
    cv2.moveWindow("Sampling", 440, 50)
    cv2.moveWindow("Kuantisasi", 860, 50)

    cv2.waitKey(0)
    cv2.destroyAllWindows()



    # Program untuk simulasi sampling dan kuantisasi pada pengolahan citra digital menggunakan bahasa pemograman python serta library OpenCV. 
    # Program ini memuat gambar, mengubahnya menjadi grayscale, melakukan sampling untuk mengecilkan resolusi gambar, dan melakukan kuantisasi untuk mengurangi tingkat keabuan. 
    # Hasil dari setiap proses ditampilkan dalam jendela terpisah.