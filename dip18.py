import cv2

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    # Perkalian dengan skalar
    kali = cv2.convertScaleAbs(
        gambar.astype("float32") * 1.5
    )

    # Pembagian dengan skalar
    bagi = cv2.convertScaleAbs(
        gambar.astype("float32") / 2
    )

    cv2.imshow("Citra Asli", gambar)
    cv2.imshow("Perkalian Skalar", kali)
    cv2.imshow("Pembagian Skalar", bagi)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
