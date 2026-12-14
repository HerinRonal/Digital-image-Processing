import cv2

gambar = cv2.imread("gambar.jpg")
if gambar is None:
    print("Gagal memuat gambar.")
else:
    abu = cv2.cvtColor(gambar, cv2.COLOR_BGR2GRAY)
    # mengurangi gangguan kecil
    blur = cv2.GaussianBlur(abu, (5, 5), 0)

    # membuat citra biner
    _, biner = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # mencari kontur
    kontur, hierarki = cv2.findContours(biner, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # menggambar kontur pada salinan citra
    hasil = gambar.copy()
    cv2.drawContours(hasil, kontur, -1, (0, 225, 0), 2)
    print("jumlah kontur :", len(kontur))
    cv2.imshow("citra asli", gambar)
    cv2.imshow("Citra biner", biner)
    cv2.imshow("Hasil kontur", hasil)

    cv2.moveWindow("citra asli", 20, 50)
    cv2.moveWindow("Citra biner", 440, 50)
    cv2.moveWindow("Hasil kontur", 860, 50)

    cv2.waitKey(0)
    cv2.destroyAllWindows()