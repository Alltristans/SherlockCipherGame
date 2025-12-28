"""
Database kasus untuk Sherlock Cipher Game
Setiap kasus memiliki story, key tersembunyi, dan cipher text/plain text
"""

CASES = [
    {
        "id": 1,
        "title": "The Scarlet Key",
        "mode": "decrypt",  # Sherlock Mode
        "story": """
Suatu malam Sherlock menemukan pesan rahasia di ruang tamu Baker Street. 
Pesan itu ditulis dengan tinta merah. Ia teringat pada kasus lama di mana 
Irene Adler pernah memberinya setangkai bunga merah yang indah. 
Sherlock tersenyum, seolah mengingat sesuatu yang penting.
        """,
        "key": "ROSE",
        "ciphertext": "LAFYEUPRRP",
        "plaintext": "MEETATNOON",
        "hint": "Ia bukan sekadar bunga, tapi tanda cinta yang merah.",
        "difficulty": "Easy"
    },
    
    {
        "id": 2,
        "title": "The Hound's Secret",
        "mode": "decrypt",
        "story": """
Dr. Watson menerima telegram dari Dartmoor tentang kasus aneh mengenai 
seekor anjing besar yang menakutkan. Dalam investigasi, mereka menemukan 
catatan kuno dengan tulisan misterius. Sherlock menyadari bahwa petunjuk 
terletak pada hewan yang menjadi pusat misteri di rawa tersebut.
        """,
        "key": "HOUND",
        "ciphertext": "CBRLCSWGKYSL",
        "plaintext": "BASKERVILLE",
        "hint": "Bukan kucing, bukan serigala. Teman setia manusia yang besar.",
        "difficulty": "Easy"
    },
    
    {
        "id": 3,
        "title": "The Crown Conspiracy",
        "mode": "encrypt",  # Moriarty Mode
        "story": """
Moriarty merencanakan pencurian mahkota kerajaan. Ia harus mengirim pesan 
rahasia kepada kroninya. Pesan harus dienkripsi dengan kata yang melambangkan 
objek kekuasaan tertinggi yang menjadi target mereka—simbol kerajaan 
yang bertahta di kepala raja.
        """,
        "key": "CROWN",
        "plaintext": "STEALTHECROWN",
        "ciphertext": "TMFBTZKBROWNOZ",
        "hint": "Apa yang dikenakan raja di kepala saat upacara?",
        "difficulty": "Medium"
    },
    
    {
        "id": 4,
        "title": "The Baker Street Address",
        "mode": "decrypt",
        "story": """
Seorang klien mengirim surat dengan alamat terenkripsi. Sherlock tahu bahwa 
kunci pesan ini adalah nomor rumahnya yang legendaris di jalan tempat 
ia tinggal. Kombinasi angka yang selalu ia sebut sebagai rumah kedua.
        """,
        "key": "TWOTWOONEBBAKER",  # 221B Baker
        "ciphertext": "PTTHNEQVLENCZY",
        "plaintext": "LONDONMYSTERY",
        "hint": "Nomor rumah Sherlock: 221B. Gabungkan dengan nama jalannya.",
        "difficulty": "Medium"
    },
    
    {
        "id": 5,
        "title": "The Violin Message",
        "mode": "decrypt",
        "story": """
Sherlock sedang memainkan alat musiknya yang paling ia cintai di malam hari.
Watson menemukan partitur musik dengan not-not yang aneh. Di balik partitur,
tertulis pesan terenkripsi. Sherlock berbisik: "Musik adalah kuncinya, Watson.
Alat musik yang menemani setiap pemikiranku."
        """,
        "key": "VIOLIN",
        "ciphertext": "FZQLEHLYZMSX",
        "plaintext": "MUSICMYSTERY",
        "hint": "Alat musik gesek dengan 4 senar, favorit Sherlock Holmes.",
        "difficulty": "Easy"
    },
    
    {
        "id": 6,
        "title": "The Moriarty Challenge",
        "mode": "encrypt",
        "story": """
Profesor Moriarty menantang Sherlock dengan teka-teki. "Aku adalah musuh 
terbesarmu, Holmes. Nama keluargaku adalah kunci untuk memahami pesanku."
Pesan yang harus dienkripsi: "DEFEATHOLMES"
        """,
        "key": "MORIARTY",
        "plaintext": "DEFEATHOLMES",
        "ciphertext": "TKGFMDFIUTKL",
        "hint": "Siapa musuh bebuyutan Sherlock Holmes?",
        "difficulty": "Easy"
    },
    
    {
        "id": 7,
        "title": "The Thames Riddle",
        "mode": "decrypt",
        "story": """
Sebuah mayat ditemukan mengapung di sungai besar yang membelah London.
Di saku korban, detektif menemukan kertas basah dengan tulisan samar.
Sherlock menyimpulkan: "Air adalah saksi bisu. Nama sungai ini 
adalah kunci dari pesan sang pembunuh."
        """,
        "key": "THAMES",
        "ciphertext": "ERYLMUDMGSMUZY",
        "plaintext": "MURDERMYSTERY",
        "hint": "Sungai terpanjang di Inggris yang mengalir melewati London.",
        "difficulty": "Medium"
    },
    
    {
        "id": 8,
        "title": "The Opium Den Secret",
        "mode": "decrypt",
        "story": """
Sherlock menyamar memasuki tempat gelap di East End London. Tempat ini 
dipenuhi asap dan bau khas. Di sana, ia menemukan catatan dalam bahasa 
sandi. Kunci pesan ini adalah nama zat yang dikonsumsi orang-orang di 
tempat haram tersebut.
        """,
        "key": "OPIUM",
        "ciphertext": "BECUERUPRV",
        "plaintext": "ADDICTION",
        "hint": "Narkotika yang umum di era Victoria, berasal dari bunga poppy.",
        "difficulty": "Hard"
    },
    
    {
        "id": 9,
        "title": "The Irene Adler Enigma",
        "mode": "encrypt",
        "story": """
Irene Adler, "The Woman" dalam hidup Sherlock, mengirim pesan cinta 
yang harus dienkripsi. Ia memilih nama panggilannya sendiri sebagai kunci.
Pesan yang harus dikirim: "TOTHEDETECTIVE"
        """,
        "key": "IRENE",
        "plaintext": "TOTHEDETECTIVE",
        "ciphertext": "UMPMDLNSRDPNXI",
        "hint": "Wanita satu-satunya yang pernah mengalahkan Sherlock Holmes.",
        "difficulty": "Medium"
    },
    
    {
        "id": 10,
        "title": "The Final Problem",
        "mode": "decrypt",
        "story": """
Di tepi air terjun Reichenbach, Sherlock menemukan pesan terakhir Moriarty.
Lokasi inilah yang menjadi saksi pertarungan terakhir mereka. Nama tempat
bersejarah ini menyimpan rahasia pesan terenkripsi sang profesor.
        """,
        "key": "REICHENBACH",
        "ciphertext": "AHBDOARLCU",
        "plaintext": "FINALFIGHT",
        "hint": "Air terjun di Swiss tempat pertarungan terakhir Holmes vs Moriarty.",
        "difficulty": "Hard"
    }
]

def get_case_by_id(case_id):
    """Mengambil kasus berdasarkan ID"""
    for case in CASES:
        if case["id"] == case_id:
            return case
    return None

def get_all_cases():
    """Mengambil semua kasus"""
    return CASES

def get_cases_by_difficulty(difficulty):
    """Mengambil kasus berdasarkan tingkat kesulitan"""
    return [case for case in CASES if case["difficulty"].lower() == difficulty.lower()]
