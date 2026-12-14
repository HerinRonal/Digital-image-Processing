
from ultralytics import YOLO
import cv2

# Memuat model YOLO
model = YOLO("yolov8n.pt")

# Membaca gambar
gambar = cv2.imread("DIP_Gebap/kendaraan.jpg")

if gambar is None:
    print("Gambar tidak ditemukan!")
    exit()

# Melakukan deteksi kendaraan
hasil = model(gambar)

# Kelas kendaraan pada dataset COCO
kelas_kendaraan = [2, 3, 5, 7]

jumlah = 0

# Menggambar hasil deteksi
for result in hasil:
    for box in result.boxes:
        kelas = int(box.cls[0])

        if kelas in kelas_kendaraan:
            jumlah += 1

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            nama = model.names[kelas]

            cv2.rectangle(
                gambar,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                gambar,
                nama,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

# Menampilkan jumlah kendaraan
print("Jumlah kendaraan:", jumlah)

# Menyimpan hasil
cv2.imwrite("DIP_Gebap/hasil_deteksi.jpg", gambar)

# Menampilkan gambar
cv2.imshow("Deteksi Kendaraan", gambar)
cv2.waitKey(0)
cv2.destroyAllWindows()
