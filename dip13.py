import cv2

gambar = cv2.imread("gambar.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
else:
    abu = cv2.cvtColor(
        gambar, cv2.COLOR_BGR2GRAY
    )

    _, biner = cv2.threshold(
        abu, 128, 255, cv2.THRESH_BINARY
    )

    jumlah, label, statistik, pusat = (
        cv2.connectedComponentsWithStats(
            biner, connectivity=8
        )
    )

    # Label pertama adalah latar belakang
    jumlah_objek = jumlah - 1

    print(
        "Jumlah komponen selain latar belakang:",
        jumlah_objek
    )

    cv2.imshow("Citra Biner", biner)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
