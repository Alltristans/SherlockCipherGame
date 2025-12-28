# 🕵️‍♂️ Sherlock Cipher Challenge 🔍

**Gamifikasi Kriptografi Playfair Cipher Bertema Sherlock Holmes**

## 📖 Tentang Game

Sherlock Cipher Challenge adalah game edukasi kriptografi yang menggunakan **Playfair Cipher**. Pemain berperan sebagai detektif yang harus memecahkan kasus-kasus misterius dengan menemukan kunci enkripsi yang tersembunyi dalam cerita.

## 🎮 Cara Bermain

### Mode Permainan

1. **🕵️ Sherlock Mode (Decrypt)**
   - Pemain diberi ciphertext (pesan terenkripsi)
   - Harus menemukan key dari clue dalam cerita
   - Dekripsi pesan untuk mengungkap plaintext

2. **🎩 Moriarty Mode (Encrypt)**
   - Pemain diberi plaintext (pesan asli)
   - Harus menemukan key dari cerita
   - Enkripsi pesan menggunakan Playfair Cipher

### Alur Permainan

1. **Baca Cerita** - Pahami narasi dan cari clue tersembunyi
2. **Tebak Key** - Masukkan kata kunci yang kamu temukan
3. **Matrix Reveal** - Jika benar, matriks Playfair akan ditampilkan
4. **Solve Cipher** - Dekripsi atau enkripsi pesan
5. **Earn Score** - Dapatkan poin untuk setiap kasus yang terpecahkan

## 🚀 Instalasi & Menjalankan Game

### Prasyarat
 - Python 3.10+ terpasang
 - (Opsional) Virtual environment untuk isolasi paket

### Langkah-langkah

1. **Clone atau download folder game ini**

2. **Buka terminal/command prompt di folder game**
   ```bash
   cd SherlockCipherGame
   ```

3. **(Opsional) Buat virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   ```

4. **Jalankan tes konsistensi kasus**
   ```bash
   python verify_cases.py
   ```

5. **Jalankan game**
   ```bash
   python game.py
   ```

### Menjalankan Versi Web (HTML/CSS/JS)

Versi web berada di folder `web` dan tidak memerlukan build atau dependency.

- Cara cepat: buka `web/index.html` langsung di browser.
- Atau gunakan server lokal dengan URL yang bisa langsung diklik:

```powershell
# dari root project
python .\serve_web.py
# Output: Serving Sherlock Cipher Web at http://localhost:8000
```

Catatan: Butuh UI versi React/TypeScript? Kita bisa konversi ke Vite + TS dan menambahkan skrip `npm run dev` bila diperlukan.


## 📁 Struktur File

```
SherlockCipherGame/
│
├── game.py                 # Game engine utama
├── playfair_cipher.py      # Implementasi Playfair Cipher
├── cases.py                # Database kasus-kasus
└── README.md               # Dokumentasi
```

## 🎯 Fitur Game

- ✅ 10 kasus menarik dengan tema Sherlock Holmes
- ✅ Story-based key discovery
- ✅ Dual mode: Encrypt & Decrypt
- ✅ Hint system untuk bantuan
- ✅ Solution reveal jika menyerah
- ✅ Scoring system
- ✅ Difficulty levels: Easy, Medium, Hard
- ✅ Beautiful ASCII interface

## 📚 Contoh Kasus

### Case 1: "The Scarlet Key"

**Story:**
> Suatu malam Sherlock menemukan pesan rahasia di ruang tamu Baker Street. 
> Pesan itu ditulis dengan tinta merah. Ia teringat pada kasus lama di mana 
> Irene Adler pernah memberinya setangkai bunga merah yang indah. 
> Sherlock tersenyum, seolah mengingat sesuatu yang penting.

**Clue:** Bunga merah → Key = `ROSE`

**Ciphertext:** `GATLMZCLRQXA`

**Plaintext:** `MEETATNOON`

## 🧩 Tentang Playfair Cipher

Playfair Cipher adalah teknik enkripsi klasik yang menggunakan matriks 5×5 huruf. Dikembangkan oleh Charles Wheatstone pada 1854, cipher ini pernah digunakan dalam perang dunia.

### Cara Kerja:
1. Buat matriks 5×5 dari kata kunci (J digabung dengan I)
2. Kelompokkan plaintext menjadi pasangan huruf (digraf)
3. Enkripsi tiap digraf berdasarkan posisi dalam matriks:
   - Baris sama → geser kanan
   - Kolom sama → geser bawah
   - Beda baris & kolom → bentuk persegi

## 🎓 Nilai Edukasi

Game ini mengajarkan:
- ✅ Dasar-dasar kriptografi klasik
- ✅ Pemecahan masalah dan logika
- ✅ Pattern recognition
- ✅ Enkripsi dan dekripsi manual

## 🏆 Scoring

- **Perfect Solution:** 100 poin
- **Wrong Decryption/Encryption:** 30 poin
- **Bonus:** Semakin sedikit attempts, semakin baik!

## 🛠️ Kustomisasi

Kamu bisa menambah kasus sendiri di file `cases.py`:

```python
{
    "id": 11,
    "title": "Your Case Title",
    "mode": "decrypt",  # atau "encrypt"
    "story": "Your story with hidden clues...",
    "key": "YOURKEY",
    "ciphertext": "ENCRYPTEDTEXT",
    "plaintext": "ORIGINALTEXT",
    "hint": "Your helpful hint",
    "difficulty": "Medium"
}
```

## 🐛 Troubleshooting

**Problem:** Import error
- **Solution:** Pastikan semua file berada di folder yang sama

**Problem:** Module not found
- **Solution:** Pastikan Python terinstall dengan benar

## 📜 Lisensi

Educational project - bebas digunakan untuk pembelajaran!

## 👨‍💻 Kredit

- **Playfair Cipher Algorithm:** Charles Wheatstone (1854)
- **Theme Inspiration:** Sir Arthur Conan Doyle's Sherlock Holmes
- **Game Design:** Educational Gamification Project

---

**Selamat bermain, Detective! 🕵️‍♂️🔍**

*"When you have eliminated the impossible, whatever remains, however improbable, must be the truth."* 
— Sherlock Holmes
