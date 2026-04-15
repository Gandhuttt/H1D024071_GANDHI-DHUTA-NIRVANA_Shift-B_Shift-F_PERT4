def diagnosa_komputer():
    knowledge_base = {
        "RAM Rusak/Kotor": {
            "gejala": ["bunyi beep berulang", "layar tidak tampil", "sering bsod"],
            
        "solusi": "Cabut RAM, bersihkan pin emasnya dengan penghapus pensil, lalu pasang kembali."},
        "Power Supply (PSU) Lemah": {
            "gejala": ["komputer sering mati mendadak", "kipas berputar pelan", "gagal booting"],
            
        "solusi": "Coba gunakan PSU cadangan yang normal atau cek tegangan menggunakan multitester."},
        "Overheat (Prosesor)": {
            "gejala": ["laptop sangat panas", "performa melambat", "mati tiba-tiba saat kerja berat"],
            
        "solusi": "Bersihkan debu pada kipas dan ganti thermal paste pada prosesor."},
        "Hardisk Corrupt/Rusak": {
            "gejala": ["loading windows sangat lama", "muncul pesan disk error", "bunyi klik pada drive"],
            "solusi": "Lakukan cek disk (chkdsk) atau segera backup data dan ganti ke SSD."
        },
        "VGA Bermasalah": {
            "gejala": ["muncul garis-garis di layar", "warna layar tidak normal", "driver sering crash"],
            "solusi": "Update driver VGA atau pastikan kartu grafis terpasang dengan sempurna di slotnya."
        }
    }

    print("=== SISTEM PAKAR DIAGNOSA KERUSAKAN KOMPUTER ===")
    print("Masukkan gejala yang Anda alami (pisahkan dengan koma).")
    print("Contoh: bunyi beep berulang, layar tidak tampil")
    print("-" * 50)
    
    input_user = input("Gejala yang dirasakan: ").lower()
    gejala_user = [g.strip() for g in input_user.split(",")]

    hasil_diagnosa = []

    for kerusakan, data in knowledge_base.items():
        match_count = len(set(gejala_user) & set(data["gejala"]))
        
        if match_count > 0:
            hasil_diagnosa.append({
                "nama": kerusakan,
                "solusi": data["solusi"],
                "skor": match_count
            })

    print("\n" + "=" * 20 + " HASIL ANALISA " + "=" * 20)
    
    if not hasil_diagnosa:
        print("Maaf, gejala tidak cocok dengan data kerusakan di sistem kami.")
        print("Saran: Segera bawa ke teknisi profesional untuk pengecekan fisik.")
    else:
        hasil_diagnosa.sort(key=lambda x: x['skor'], reverse=True)
        
        print(f"Ditemukan {len(hasil_diagnosa)} kemungkinan kerusakan:\n")
        for i, hasil in enumerate(hasil_diagnosa, 1):
            print(f"{i}. Kerusakan: {hasil['nama']}")
            print(f"   Solusi   : {hasil['solusi']}")
            print("-" * 30)

if __name__ == "__main__":
    diagnosa_komputer()