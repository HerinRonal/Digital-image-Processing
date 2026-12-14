import cv2

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    tinggi, lebar = gambar.shape[:2]

    # Titik pusat gambar
    pusat = (lebar // 2, tinggi // 2)

    # Membentuk matriks rotasi
    M = cv2.getRotationMatrix2D(
        pusat, 45, 1.0
    )

    # Melakukan rotasi
    hasil = cv2.warpAffine(
        gambar, M, (lebar, tinggi)
    )

    cv2.imshow("Citra Asli", gambar)
    cv2.imshow("Hasil Rotasi 45 Derajat", hasil)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
