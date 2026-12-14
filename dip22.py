import cv2

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    # Memperbesar gambar 1,5 kali
    besar = cv2.resize(
        gambar, None, fx=1.5, fy=1.5
    )

    # Memperkecil gambar menjadi 50%
    kecil = cv2.resize(
        gambar, None, fx=0.5, fy=0.5
    )

    cv2.imshow("Citra Asli", gambar)
    cv2.imshow("Citra Diperbesar", besar)
    cv2.imshow("Citra Diperkecil", kecil)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
