
import csv
import statistics


class NilaiMahasiswa:
    def __init__(self):
        self.data = [
            ["Nama", "Nilai"],
            ["Mahasiswa A", 85],
            ["Mahasiswa B", 75],
            ["Mahasiswa C", 90],
            ["Mahasiswa D", 65],
            ["Mahasiswa E", 80]
        ]
        self.nilai = []

    # Membuat dataset CSV
    def buat_csv(self):
        with open("nilai.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(self.data)

        print("File CSV berhasil dibuat.")

    # Membaca dataset CSV
    def baca_csv(self):
        self.nilai = []

        with open("nilai.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                self.nilai.append(float(row["Nilai"]))

    # Analisis statistik
    def analisis_statistik(self):
        print("\nANALISIS STATISTIK")
        print("Jumlah Data :", len(self.nilai))
        print("Mean        :", statistics.mean(self.nilai))
        print("Median      :", statistics.median(self.nilai))
        print("Minimum     :", min(self.nilai))
        print("Maximum     :", max(self.nilai))
        print("Variance    :", statistics.variance(self.nilai))
        print("Std Dev     :", statistics.stdev(self.nilai))

    # Visualisasi sederhana
    def tampilkan_grafik(self):
        print("\nGRAFIK NILAI MAHASISWA")

        for i, n in enumerate(self.nilai):
            print("MHS", i + 1, "|" + "#" * int(n / 5), n)


# Program utama
if __name__ == "__main__":
    mahasiswa = NilaiMahasiswa()

    mahasiswa.buat_csv()
    mahasiswa.baca_csv()
    mahasiswa.analisis_statistik()
    mahasiswa.tampilkan_grafik()
