daftar_tugas = []

# Bagian Farel: Tambah tugas
def tambah_tugas(judul):
    if not validasi_judul(judul):
        print("Error: Judul tugas tidak boleh kosong!")
        return
    daftar_tugas.append({"judul": judul.strip(), "selesai": False})
    print(f"Tugas '{judul.strip()}' berhasil ditambahkan.")

# Bagian Farel: Tampilkan daftar tugas
def tampilkan_tugas():
    if not daftar_tugas:
        print("Daftar tugas masih kosong.")
        return
    print("\n--- Daftar Tugas ---")
    for i, tugas in enumerate(daftar_tugas, start=1):
        status = "Selesai" if tugas["selesai"] else "Belum"
        print(f"{i}. [{status}] {tugas['judul']}")
#bagian fairuz validasi input
def validasi_judul(judul):
    return len(judul.strip()) > 0

#bagian fairuz tandai tugas selesai
def tandai_selesai(nomor):
    if 1 <= nomor <= len(daftar_tugas):
        daftar_tugas[nomor - 1]["selesai"] = True
        print(f"Tugas '{daftar_tugas[nomor - 1]['judul']} ditanda selesai.")
    else:
        print("Error: Nomor tugas tidak valid!")
