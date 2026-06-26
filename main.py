# main.py
import sys
import database

history_hapus = database.Stack()

def tampilkan_jadwal():
    ll = database.load_data()
    data_list = []
    curr = ll.head
    while curr is not None:
        data_list.append(curr.data)
        curr = curr.next
        
    if not data_list:
        print("\n[ Jadwal masih kosong ]")
        return

    # Algoritma Bubble Sort: mengurutkan berdasarkan jam mulai kuliah
    n = len(data_list)
    for i in range(n):
        for j in range(0, n-i-1):
            if data_list[j]['jam'] > data_list[j+1]['jam']:
                data_list[j], data_list[j+1] = data_list[j+1], data_list[j]

    print("\n=== DAFTAR JADWAL KULIAH ===")
    print(f"{'ID':<4} | {'Hari':<10} | {'Mata Kuliah':<20} | {'Dosen':<15} | {'Jam':<6} | {'Ruang':<6}")
    print("-" * 70)
    for j in data_list:
        print(f"{j['id']:<4} | {j['hari']:<10} | {j['matkul']:<20} | {j['dosen']:<15} | {j['jam']:<6} | {j['ruang']:<6}")

def tambah_jadwal():
    ll = database.load_data()
    curr = ll.head
    max_id = 0
    while curr is not None:
        if int(curr.data['id']) > max_id:
            max_id = int(curr.data['id'])
        curr = curr.next
        
    print("\n--- Tambah Jadwal Baru ---")
    hari = input("Hari        : ")
    matkul = input("Mata Kuliah : ")
    dosen = input("Dosen       : ")
    jam = input("Jam Mulai   : ")
    ruang = input("Ruangan     : ")
    
    if not hari or not matkul or not dosen or not jam or not ruang:
        print("❌ Semua kolom wajib diisi!")
        return
        
    baru = {"id": str(max_id + 1), "hari": hari, "matkul": matkul, "dosen": dosen, "jam": jam, "ruang": ruang}
    ll.append(baru)
    database.save_data(ll)
    print("✓ Jadwal berhasil disimpan!")

def cari_jadwal():
    key = input("\nCari Nama Matkul/Dosen: ").lower()
    if not key:
        return
    ll = database.load_data()
    curr = ll.head
    ada = False
    print("\n--- Hasil Pencarian ---")
    while curr is not None:
        j = curr.data
        if key in j['matkul'].lower() or key in j['dosen'].lower():
            print(f"[{j['id']}] {j['hari']} - {j['matkul']} ({j['jam']}) di {j['ruang']}")
            ada = True
        curr = curr.next
    if not ada: 
        print("Data tidak ditemukan.")

def edit_jadwal():
    id_target = input("\nMasukkan ID Jadwal yang mau diedit: ")
    ll = database.load_data()
    curr = ll.head
    while curr is not None:
        if curr.data['id'] == id_target:
            print("Isi data baru (kosongkan jika tidak ingin diubah):")
            h = input(f"Hari ({curr.data['hari']}): ") or curr.data['hari']
            m = input(f"Matkul ({curr.data['matkul']}): ") or curr.data['matkul']
            d = input(f"Dosen ({curr.data['dosen']}): ") or curr.data['dosen']
            j = input(f"Jam ({curr.data['jam']}): ") or curr.data['jam']
            r = input(f"Ruang ({curr.data['ruang']}): ") or curr.data['ruang']
            
            curr.data.update({"hari": h, "matkul": m, "dosen": d, "jam": j, "ruang": r})
            database.save_data(ll)
            print("✓ Berhasil diupdate!")
            return
        curr = curr.next
    print("ID tidak ditemukan.")

def hapus_jadwal():
    id_target = input("\nMasukkan ID Jadwal yang akan dihapus: ")
    ll = database.load_data()
    curr = ll.head
    prev = None
    while curr is not None:
        if curr.data['id'] == id_target:
            history_hapus.push(curr.data) # Simpan data ke Stack sebelum dihapus
            if prev is None:
                ll.head = curr.next
            else:
                prev.next = curr.next
            database.save_data(ll)
            print("✓ Jadwal berhasil dihapus.")
            return
        prev = curr
        curr = curr.next
    print("ID tidak ditemukan.")

def undo_hapus():
    data = history_hapus.pop()
    if not data:
        print("\nTidak ada riwayat penghapusan.")
        return
    ll = database.load_data()
    ll.append(data)
    database.save_data(ll)
    print(f"✓ Undo Berhasil! Data '{data['matkul']}' dikembalikan.")

# Menu Loop Utama Terminal
while True:
    print("\n==============================")
    print("  SISTEM PENJADWALAN KULIAH  ")
    print("==============================")
    print("1. Tampilkan Jadwal (Sorting)")
    print("2. Tambah Jadwal")
    print("3. Cari Jadwal")
    print("4. Edit Jadwal")
    print("5. Hapus Jadwal")
    print("6. Undo Hapus (Stack)")
    print("7. Keluar")
    pilihan = input("Pilih Menu: ")
    
    if pilihan == "1": tampilkan_jadwal()
    elif pilihan == "2": tambah_jadwal()
    elif pilihan == "3": cari_jadwal()
    elif pilihan == "4": edit_jadwal()
    elif pilihan == "5": hapus_jadwal()
    elif pilihan == "6": undo_hapus()
    elif pilihan == "7": sys.exit()
    else: print("Pilihan salah!")