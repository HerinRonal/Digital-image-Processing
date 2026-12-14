import cv2

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    # Mengubah ukuran gambar
    ukuran_baru = cv2.resize(
        gambar, None, fx=1.5, fy=1.5
    )

    # Meningkatkan kecerahan
    hasil = cv2.convertScaleAbs(
        ukuran_baru, alpha=1, beta=40
    )

    cv2.imshow("Citra Asli", gambar)
    cv2.imshow("Citra Hasil", hasil)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
