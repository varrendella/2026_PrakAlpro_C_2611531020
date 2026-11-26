daftar_kelas = input().split()

daftar_pengumpul = input().split()
pengumpul = set(daftar_pengumpul)

belum_mengumpulkan =[]
for nomor in daftar_kelas: 
    if nomor not in pengumpul:
        belum_mengumpulkan.append(nomor)

jumlah_belum_mengumpulkan = len(belum_mengumpulkan)
jumlah_sudah = len(daftar_kelas) - jumlah_belum_mengumpulkan

print(f"submitted: {jumlah_sudah} students")
print(f"not submitted: {jumlah_belum_mengumpulkan} students")

for nomor in belum_mengumpulkan:
    print(nomor)

