import cv2

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    terang = cv2.convertScaleAbs(
        gambar, alpha=1, beta=60
    )

    gelap = cv2.convertScaleAbs(
        gambar, alpha=1, beta=-60
    )

    cv2.imshow("Citra Asli", gambar)
    cv2.imshow("Citra Lebih Terang", terang)
    cv2.imshow("Citra Lebih Gelap", gelap)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
