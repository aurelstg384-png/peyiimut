nilai_siswa = [85, 72, 90, 60, 45, 78, 88]

lulus = 0
tidak_lulus = 0

for nilai in nilai_siswa:
    if nilai >= 75:
        lulus += 1
    else:
        tidak_lulus += 1

total = 0
for n in nilai_siswa:
    total += nilai

rata_rata = total / len(nilai_siswa)

print("Daftar nilai dan grade:")
for nilai in nilai_siswa:
    if nilai >=90:
        grade = "A"
    elif nilai >= 80:
        grade = "B"
    elif nilai >= 70:
        grade = "C"
    elif nilai >= 60:
        grade = "D"
    else:
        grade = "E"

        print(f"Nilai: {nilai} Grade:
     {grade}")

print("\n--- Hasil Akhir ---")
print("Jumlah siswa:", len(nilai_siswa))
print("Siswa lulus:", lulus)
print("Siswa tidak lulus:", tidak_lulus)
print("Rata-rata nilai:", rata_rata)