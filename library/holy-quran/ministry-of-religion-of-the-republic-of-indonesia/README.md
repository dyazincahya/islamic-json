# Dataset Al-Qur’an Kemenag dan Referensi Tajweed

Dokumentasi ini menjelaskan asal data, struktur JSON, anotasi tajweed (tajwid), batas penggunaan, dan cara membaca dataset dengan aman.

Dataset memuat **114 surah, 6.236 ayat, dan indeks 30 juz**. Teks Arab dan terjemahan Indonesia merupakan snapshot lokal yang diturunkan dari layanan Qur’an Kementerian Agama Republik Indonesia. Terjemahan English, indeks juz, dan referensi tajweed mempunyai sumber masing-masing; nama direktori ini **tidak berarti seluruh komponen diterbitkan atau disahkan oleh Kemenag**.

> **Penting:** anotasi tajweed di sini adalah data bantu pembelajaran dan pengembangan aplikasi. Lapisan referensi berstatus `reference-derived-noncertified`, dengan `certified: false` dan `scholarly: null`. Data ini bukan sertifikasi bacaan, bukan pengganti talaqqi atau bimbingan guru, dan bukan bukti persetujuan Kemenag, penulis sumber, ataupun ulama. Kehadiran anotasi pada seluruh ayat tidak berarti seluruh kejadian hukum tajweed telah terdeteksi.

## Daftar isi

1. [Isi direktori](#isi-direktori)
2. [Asal dan pemeliharaan data](#asal-dan-pemeliharaan-data)
3. [Struktur data surah dan ayat](#struktur-data-surah-dan-ayat)
4. [Indeks juz dan metadata](#indeks-juz-dan-metadata)
5. [Tiga lapisan anotasi tajweed](#tiga-lapisan-anotasi-tajweed)
6. [Katalog hukum tajweed](#katalog-hukum-tajweed)
7. [Sumber pembelajaran dan sitasi](#sumber-pembelajaran-dan-sitasi)
8. [Konteks bacaan dan kasus khusus](#konteks-bacaan-dan-kasus-khusus)
9. [Kontrak anotasi referensi](#kontrak-anotasi-referensi)
10. [Indeks teks, hash, dan rendering](#indeks-teks-hash-dan-rendering)
11. [Contoh pembacaan data](#contoh-pembacaan-data)
12. [Validasi dan pembaruan](#validasi-dan-pembaruan)
13. [Snapshot dan batas cakupan](#snapshot-dan-batas-cakupan)
14. [Database SQLite dan ekspor SQL](databases/README.md)


## Isi direktori

```text
.
├── README.md
├── databases/
│   ├── README.md
│   ├── manifest.json
│   ├── sqlite/quran.db
│   ├── mysql/quran.sql
│   └── postgresql/quran.sql
├── surah.json
├── juz.json
├── tajweed-rules.json
└── surah/
    ├── 1.json
    ├── 2.json
    ├── ...
    └── 114.json
```

| File | Kegunaan |
| --- | --- |
| [surah.json](surah.json) | Indeks 114 surah untuk daftar dan navigasi. |
| [juz.json](juz.json) | Batas awal dan akhir 30 juz. |
| [tajweed-rules.json](tajweed-rules.json) | Katalog hukum, petunjuk, konteks, sumber, dan keterbatasan tajweed. |
| [surah/{nomor}.json](surah/1.json) | Teks, terjemahan, tafsir, metadata Kemenag, dan anotasi satu surah. |
| [databases/README.md](databases/README.md) | SQLite, ekspor MySQL/PostgreSQL, skema, kueri, dan pemeriksaan rilis. |

Terdapat **117 file JSON**: tiga file indeks/katalog dan 114 file surah. README ini bukan bagian dari identitas JSON dataset. Daftar endpoint repositori tersedia di [catalog.json](../../../catalog.json); ringkasan koleksi berada di [README induk](../README.md).

## Asal dan pemeliharaan data

### Teks Arab dan terjemahan Indonesia

Sumber utamanya adalah [Qur’an Kemenag](https://quran.kemenag.go.id). Skrip pemeliharaan repositori, [validate_kemenag_surah.py](../../../scripts/validate_kemenag_surah.py), menggunakan pola endpoint:

```text
https://web-api.qurankemenag.net/quran-ayah?start=0&limit=300&surah={nomor_surah}
```

Dalam proses pembaruan, nilai `arabic` dari respons menjadi `text` per ayat dan nilai `translation` menjadi terjemahan Indonesia. Metadata respons disimpan di bagian `kemenag`. Skrip memeriksa respons seluruh 114 surah dan urutan ID global 6.236 ayat.

Dataset ini adalah **snapshot lokal**, bukan koneksi langsung ke API. Pembacaan file JSON tidak membutuhkan akses jaringan. Jangan menganggap file selalu identik dengan versi terbaru situs atau layanan Kemenag. Ketersediaan endpoint dan bentuk respons eksternal juga dapat berubah.

### Tafsir Indonesia

Tafsir Kemenag tersimpan dalam `tafsir.id.text`. Sumber distribusi yang dirujuk repositori adalah [quran-api-with-php-codeigniter — data surah Kemenag](https://github.com/dyazincahya/quran-api-with-php-codeigniter/tree/master/public/assets/quran/kemenag/surah), dengan sumber institusional [Qur’an Kemenag](https://quran.kemenag.go.id).

Jalur pembaruan teks Arab dan terjemahan Indonesia tidak boleh dianggap sebagai bukti bahwa tafsir ikut diunduh ulang pada waktu yang sama. Skrip mempertahankan bidang lain yang telah ada, termasuk tafsir dan terjemahan English.

### Terjemahan English

Terjemahan English adalah karya **Talal Itani**, bersumber dari [Tanzil.net](https://tanzil.net), melalui [koleksi terjemahan English quran-api-with-php-codeigniter](https://github.com/dyazincahya/quran-api-with-php-codeigniter/tree/master/public/assets/quran/other/translation/en). Metadata `.sources` pada koleksi sumber mencatat penerjemah dan sumber tersebut.

Terjemahan ini bukan terjemahan English yang diklaim diterbitkan Kemenag. Dataset juga tidak menyatakan adanya tafsir English: bagian tafsir yang dijelaskan di sini adalah `tafsir.id`.

### Indeks juz

File `juz.json` mencantumkan sumber [Ucok23/quran-data](https://github.com/Ucok23/quran-data/blob/main/data/juz.json) dan atribusi lisensi `(MIT) Ucok Isa Lubis <ulubis98@gmail.com>`.

### Referensi tajweed

Anotasi referensi dibentuk oleh generator berdasarkan katalog dan sumber pembelajaran yang dijelaskan di bawah. **Anotasi tersebut bukan keluaran resmi API Kemenag.** Riwayat anotasi lama juga tidak boleh disamakan dengan asal teks Arab atau dengan proses generator referensi yang baru.

## Struktur data surah dan ayat

Berkas `surah/1.json` memiliki objek pembungkus dengan kunci string `"1"`; berkas lain mengikuti nomor surah masing-masing. Di dalamnya terdapat bidang berikut:

| Bidang | Isi |
| --- | --- |
| `number` | Nomor surah; pada file surah saat ini berupa string. |
| `number_of_ayah` | Jumlah ayat; pada file surah saat ini berupa string. |
| `name`, `name_latin` | Nama surah. |
| `text` | Peta nomor ayat string ke teks Arab yang menjadi acuan anotasi. |
| `translations.id` | Nama surah dan terjemahan Indonesia; teks ayat berada di `text`. |
| `translations.en` | Nama surah dan terjemahan English; teks ayat berada di `text`. |
| `tafsir.id.text` | Peta nomor ayat string ke tafsir Indonesia. |
| `kemenag` | Metadata sumber surah dan ayat. |
| `tajweed` | Anotasi lama yang dipertahankan. |
| `tajweed_basic` | Anotasi dasar parsial yang terikat pada teks. |
| `tajweed_reference` | Anotasi referensi kontekstual yang terikat pada teks dan katalog. |

Nomor dan jumlah dalam indeks dapat berupa integer, sedangkan bidang serupa dalam file surah berupa string. Lakukan konversi tipe secara eksplisit ketika diperlukan. Kunci ayat dalam peta tetap berupa string, misalnya `text["1"]`.

### Teks acuan dan metadata sumber

Teks acuan tampilan dan anotasi adalah:

```text
objek["nomor_surah"]["text"]["nomor_ayat"]
```

Pada snapshot ini nilainya sesuai dengan `kemenag.ayah[nomor_ayat].arabic`. Metadata ayat menyertakan bidang seperti:

- `arabic`, `arabic_words`, `kitabah`, dan `latin`;
- `translation` dan `footnotes`;
- `id`, `ayah`, `surah`, dan `surah_id`;
- `juz`, `manzil`, `page`, dan `quarter_hizb`;
- `updated_at`.

`kemenag.surah` menyimpan metadata surah dari sumber. Pertahankan properti yang tidak dikenal dan nilai `null` saat membuat salinan atau alat konversi.

**Jangan mengganti `text` dengan `kitabah` untuk menjalankan anotasi.** Keduanya merupakan representasi sumber yang berbeda; kemiripan visual tidak menjamin kesamaan Unicode, hash, atau posisi karakter. `updated_at` merupakan metadata sumber, bukan bukti waktu unduh snapshot.

## Indeks juz dan metadata

Dalam `juz.json`, `data` berisi 30 objek dengan bentuk seperti berikut:

```json
{
  "index": 1,
  "start": {"index": 1, "verse": 1},
  "end": {"index": 2, "verse": 141}
}
```

`index` terluar adalah nomor juz. Pada `start` dan `end`, `index` berarti **nomor surah**, sedangkan `verse` berarti nomor ayat. Batas tersebut menyatakan ayat awal dan akhir juz.

Terdapat **15 perbedaan** antara metadata mentah `kemenag.ayah[].juz` dan pembagian indeks navigasi. Metadata sumber dipertahankan, tidak diam-diam ditulis ulang. Untuk navigasi juz, gunakan keanggotaan berdasarkan `juz.json`, bukan semata-mata nilai mentah pada setiap ayat.

Pemeriksaan pembagian dilakukan dengan pembanding [metadata Tanzil](https://tanzil.net/docs/quran_metadata), [XML metadata Tanzil](https://tanzil.net/res/text/metadata/quran-data.xml), dan [endpoint juz Quran.com](https://api.quran.com/api/v4/juzs). Ini bukan pernyataan bahwa Kemenag telah mengakui kesalahan tertentu ataupun bahwa seluruh pembanding mempunyai silsilah data yang independen.

## Tiga lapisan anotasi tajweed

Ketiga bidang berikut mempunyai tujuan dan kontrak berbeda. **Jangan digabung sebagai daftar highlight yang setara.**

| Lapisan | Tujuan | Status dan perhatian |
| --- | --- | --- |
| `tajweed` | Kompatibilitas dan audit anotasi impor lama. | Asal review tidak dipastikan; sebagian offset historis tidak aman untuk langsung dirender. |
| `tajweed_basic` | Fallback hukum dasar yang dapat diperiksa terhadap teks. | Referensi parsial, bukan sertifikasi dan bukan persetujuan atas data lama. |
| `tajweed_reference` | Referensi hukum dengan konteks bacaan, katalog, dan sitasi. | Turunan referensi, tidak tersertifikasi; memerlukan validasi dan interpretasi semantik. |

### 1. `tajweed`: anotasi lama

Strukturnya berupa array per ayat, dengan `class`, `start`, dan `end`. Contoh lama pada 1:1:

```json
[{"class":"madd-arid-lissukun","end":36,"start":34}]
```

Contoh ini mendokumentasikan bentuk data, **bukan rekomendasi menampilkan rentangnya tanpa pemeriksaan**. Sebanyak 32.816 rentang lama dipertahankan untuk kompatibilitas/audit. Jangan otomatis menafsirkan kontrak offset lama sebagai kontrak anotasi baru.

### 2. `tajweed_basic`: referensi dasar parsial

Setiap ayat mempunyai envelope dengan:

| Bidang | Nilai atau fungsi |
| --- | --- |
| `schema` | `quran-basic-annotation/1` |
| `state` | `basic-reference-partial` |
| `certified`, `scholarly` | `false`, `null` |
| `payload_sha256` | Hash JSON kanonis dari `payload`. |
| `payload` | Identitas ayat, hash teks, versi generator, kebijakan rentang, dan anotasi. |

Payload mencakup `surah`, `ayah`, `arabic_sha256`, `annotations`, `generator_sha256`, serta:

- `generator_version`: `basic-reference-v1`;
- `index_convention`: `utf16-half-open`;
- `boundary_policy`: `base-plus-marks-v1`;
- `overlap_policy`: `disallow`;
- `context`: `cross-word-wasal-potential; no-cross-ayah`;
- `reference`: `Hafs an Asim via Ash-Shatibiyyah`;
- `reference_document`: identitas dokumen referensi.

Lapisan ini mencakup sembilan keluarga dasar: izhar halqi, ikhfa, iqlab, idgham bighunnah, idgham bilaghunnah, ikhfa syafawi, idgham mimi, izhar syafawi, dan ghunnah. Potensi hukum antarkata berlaku ketika disambung; lapisan dasar tidak menyimpulkan hukum lintas ayat.

### 3. `tajweed_reference`: referensi kontekstual

Seluruh 6.236 ayat memiliki envelope referensi. Envelope dapat ada tanpa membuktikan seluruh kejadian tajweed pada ayat tersebut sudah dicakup. Jalur bacaan yang dinyatakan adalah **Hafs dari ‘Asim melalui asy-Syathibiyyah**, dengan identitas mesin `HafsShatibiyyah`.

`tajweed_validation`, apabila ditemukan pada data impor, adalah metadata review opsional. Bidang itu bukan bagian yang dijamin ada pada semua ayat dan tidak otomatis dibuat sebagai tanda persetujuan oleh lapisan referensi.

## Katalog hukum tajweed

[tajweed-rules.json](tajweed-rules.json) menggunakan:

- `schema`: `quran-contextual-catalog/1`;
- `version`: `contextual-catalog-v1`;
- `reading`: `HafsShatibiyyah`;
- `status`: `reference-derived-noncertified`;
- `certified`: `false`, `scholarly`: `null`.

Bagian utamanya adalah `source_registry`, `rules`, dan `limitations`. Terdapat **42 entri aturan** yang saat ini berstatus implementasi `reference-supported`. Artinya aturan mempunyai dukungan referensi untuk implementasi ini, **bukan** lengkap untuk seluruh kejadian ataupun tersertifikasi. Status pengembangan `planned`, bila digunakan pada versi lain, tidak berarti siap ditampilkan.

### Daftar identitas aturan

| Kelompok | ID kanonis |
| --- | --- |
| Nun sukun/tanwin, mim sukun, ghunnah — 9 | `izhar-halqi`, `ikhfa`, `iqlab`, `idgham-bighunnah`, `idgham-bilaghunnah`, `ikhfa-syafawi`, `idgham-mimi`, `izhar-syafawi`, `ghunnah` |
| Madd — 14 | `madd-natural`, `madd-muttasil`, `madd-munfasil`, `madd-badal`, `madd-lazim-kalimi-heavy`, `madd-lazim-kalimi-light`, `madd-lazim-harfi-heavy`, `madd-lazim-harfi-light`, `madd-arid`, `madd-leen`, `madd-iwadh`, `madd-silah-short`, `madd-silah-long`, `madd-tamkin` |
| Huruf pembuka dan qalqalah — 2 | `opening-letters`, `qalqalah` |
| Lam — 4 | `lam-sun`, `lam-moon`, `lam-divine-heavy`, `lam-divine-light` |
| Ra — 2 | `ra-heavy`, `ra-light` |
| Idgham antarkonsonan — 3 | `idgham-identical`, `idgham-similar`, `idgham-close` |
| Hamzah wasal — 1 | `hamzat-wasl` |
| Bacaan khusus dan batas surah — 7 | `sakt`, `imalah`, `ishmam`, `tashil`, `special-stopping`, `ana`, `surah-boundary` |

Gunakan deskripsi katalog untuk penjelasan setiap hukum, bukan menebak ketentuan dari nama ID. Misalnya, tebal/tipis ra dan lam bergantung pada kondisi bacaan; tidak semua huruf yang sama menerima hukum yang sama.

### Bidang setiap aturan

| Bidang | Makna |
| --- | --- |
| `id`, `aliases`, `family`, `reading` | Identitas kanonis, nama kompatibilitas, kelompok, dan jalur bacaan. |
| `name`, `trigger`, `guidance` | Nama, pemicu, dan petunjuk dengan teks `id` dan `en`. |
| `citations` | Kunci rujukan dalam `source_registry`. |
| `contexts` | Konteks bacaan yang relevan. |
| `duration_counts` | Nilai hitungan yang berlaku sesuai syarat/konteks. |
| `alternatives` | Deskripsi alternatif bacaan yang dilokalkan. |
| `display_role` | Peran semantik untuk penyajian, bukan kode warna baku. |
| `implementation_status` | Status dukungan implementasi. |
| `conditions` | Syarat `positive`, `negative`, dan `exception`. |
| `evidence_note` | Catatan bukti dan batas penafsiran dalam `id` dan `en`. |

Dalam objek terjemahan, `id` berarti **bahasa Indonesia**. Pada objek aturan, `id` berarti **identitas aturan**.

Alias kompatibilitas antara lain:

| Alias | ID kanonis |
| --- | --- |
| `madd-wajib` | `madd-muttasil` |
| `madd-jaiz` | `madd-munfasil` |
| `madd-lazim-mutsaqal-harfi` | `madd-lazim-harfi-heavy` |
| `madd-lazim-mukhofaf-harfi` | `madd-lazim-harfi-light` |
| `madd-arid-lissukun` | `madd-arid` |

Alias membantu pencocokan nama, bukan memigrasikan atau mengesahkan rentang anotasi lama secara otomatis.

## Sumber pembelajaran dan sitasi

### Sumber utama

Pelajaran [About Tajweed — Tajweed Rules](https://www.abouttajweed.com/tajweed-rules) menjadi rujukan utama katalog. Contoh entri sumber:

- `AT35`: [The making clear of the noon saakinah and tanween](https://www.abouttajweed.com/tajweed-rules/47-the-noon-saakinah-and-tanween/35-the-making-clear-of-the-noon-saakinah-and-tanween).
- `AT99`: [Special words for Hafs ‘an ‘Aasim by the way of Ash-Shaatibiyyah, bagian 2](https://www.abouttajweed.com/tajweed-rules/66-words-hafs-an-aasim-min-tareeq-ash-shatibiyy/99-special-words-for-hafs-an-aasim-by-the-way-of-ash-shaatibiyyah-2).

### Sumber pelengkap

Rujukan pelengkap dipakai secara terbuka ketika materi utama belum mencukupi:

- ‘Abd al-Fattah al-Marsafi, *Hidayat al-Qari ila Tajwid Kalam al-Bari*, melalui Quranpedia: [jilid 1, halaman 255](https://quranpedia.net/book/302/1/255), [jilid 2, halaman 569](https://quranpedia.net/book/302/2/569), dan [jilid 2, halaman 577](https://quranpedia.net/book/302/2/577).
- Materi pengajaran pelengkap: [Al-Madd Al-Tamkeen](https://heesbees.wordpress.com/2011/07/12/al-madd-al-tamkeen-tajweed-rule/) dan [Al-Idghaam and its branches](https://heesbees.wordpress.com/2013/02/24/al-idghaam-and-its-branches-tajweed-rules/).

Penggunaan sumber tersebut bukan sertifikasi jalur bacaan oleh penulisnya dan bukan dukungan penulis terhadap dataset atau aplikasi pengguna.

### Menelusuri sitasi

`citations` berisi kunci seperti `AT35`, `HQ-*`, `SUP-*`, atau `SPECIAL-*`. Kunci ini **bukan skor keyakinan atau stempel persetujuan**. Resolusikan ke `source_registry[kunci]` dalam katalog untuk URL dan metadata provenance, pengambilan, atau hash yang tersedia. Jangan menyusun URL dengan menebak dari nama kunci.

## Konteks bacaan dan kasus khusus

| Konteks | Makna praktis |
| --- | --- |
| `wasal` | Bacaan disambung ke bagian berikutnya. |
| `waqaf` | Bacaan dihentikan pada posisi yang relevan. |
| `ibtida` | Bacaan dimulai pada posisi yang relevan. |
| `surah-boundary` | Pilihan bacaan saat berpindah surah. |

Hukum yang berlaku saat berhenti tidak boleh ditampilkan sebagai instruksi tanpa syarat ketika pembaca menyambung. Sebaliknya, hukum pertemuan antarkata/ayat dapat tidak berlaku jika pembaca berhenti sebelum pertemuan itu.

`duration_counts` harus dibaca bersama syarat dan alternatifnya. Deretan angka bukan pilihan bebas untuk setiap posisi dan bukan hitungan yang dijumlahkan antaraturan. Madd tamkin diperlakukan sebagai subjenis madd alami, bukan alasan menambahkan durasi kedua. Jangan mengarang hitungan tetap untuk sakt, gerakan bacaan khusus, atau ghunnah dari label saja.

### Contoh posisi khusus yang dirujuk implementasi

- **Sakt saat melanjutkan:** 18:1 menuju 18:2, 36:52, 75:27, dan 83:14. Konteks melanjutkan penting; jangan menyamakan sakt dengan waqaf biasa.
- **Imalah:** 11:41.
- **Ishmam:** 12:11, dengan alternatif ikhtilas yang diizinkan pada referensi; jangan menghapus alternatif itu hanya karena ID aturannya `ishmam`.
- **Tashil:** 41:44.
- **Pengecualian silah:** 25:69 dan 39:7.
- **Pilihan berhenti/menyambung khusus:** 76:4.
- **Ana:** 63 kemunculan yang terikat sumber, termasuk dua penulisan pada 20:14. Deteksi berdasarkan tanda karakter semata tidak cukup.
- **Batas Al-Anfal–At-Taubah:** 8:75 menuju 9:1 mempunyai pilihan wasl, sakt, atau waqf tanpa basmalah; jangan menetapkan hitungan sakt buatan.
- **Huruf pembuka Ali ‘Imran:** 3:1 menuju 3:2 mempunyai ketentuan mim akhir ketika disambung dengan fathah; 6 hitungan diutamakan atau 2, sedangkan ketika berhenti 6. Huruf pembuka 42:1–2 juga melibatkan lebih dari satu ayat.

Kumpulan fixture khusus berisi 74 rekaman tetap: 11 rekaman khusus dan 63 rekaman ana. Angka tersebut adalah jumlah rekaman fixture, bukan jumlah seluruh peristiwa tajweed unik dalam Al-Qur’an. Penjelasan singkat di sini tidak menggantikan rincian syarat dalam katalog dan sumber pengajaran.

## Kontrak anotasi referensi

### Envelope `tajweed_reference`

| Bidang | Nilai atau fungsi |
| --- | --- |
| `schema` | `quran-contextual-reference/1` |
| `catalog_version` | `contextual-catalog-v1` |
| `generator_version` | `contextual-runtime-v1` |
| `reading` | `HafsShatibiyyah` |
| `status` | `reference-derived-noncertified` |
| `certified`, `scholarly` | `false`, `null` |
| `arabic_sha256` | SHA-256 teks Arab ayat pemilik. |
| `catalog_sha256` | Identitas katalog kanonis. |
| `generator_sha256` | Identitas artefak generator. |
| `payload_sha256` | SHA-256 payload JSON kanonis. |
| `payload` | Identitas ayat, kebijakan indeks, dan anotasi. |

Payload memuat `surah`, `ayah`, `index_convention: "utf16-half-open"`, `boundary_policy: "base-plus-marks-v1"`, `overlap_policy: "semantic-overlap"`, serta `annotations`.

### Anotasi dan referensi teks

Satu anotasi mempunyai `id`, `rule_id`, `contexts`, `citations`, dan `references`. Tiap referensi memuat:

- `surah` dan `ayah`: identitas ayat yang dirujuk;
- `text_sha256`: hash **seluruh teks ayat** yang dirujuk;
- `range_utf16`: pasangan `[start, end]`, atau `null` untuk referensi tanpa rentang;
- `exact`: substring persis pada rentang tersebut, atau `null` untuk referensi tanpa rentang.

Berikut cuplikan satu anotasi nyata, **bukan envelope lengkap** dan bukan payload pengganti:

```json
{
  "citations": ["AT59"],
  "contexts": ["wasal", "waqaf"],
  "id": "consonants-1-1-17-ra-heavy-WASAL, WAQAF",
  "references": [
    {
      "ayah": 1,
      "exact": "رَّ",
      "range_utf16": [17, 20],
      "surah": 1,
      "text_sha256": "0961519103482a0cf25b69566a588b1092dfb6ffdd129adccfedeefad7c9e55f"
    }
  ],
  "rule_id": "ra-heavy"
}
```

Rentang selalu lokal terhadap ayat pada referensi tersebut, **bukan** posisi dalam gabungan beberapa ayat. Anotasi lintas ayat mengikat seluruh ayat tetangga yang dirujuk; validasi hanya ayat pemilik tidak cukup. Referensi `null` pada instruksi batas surah memang dapat berupa petunjuk tanpa highlight, bukan rentang rusak.

### Batas format pertukaran v1

Format v1 dapat menyimpan rentang penutup beberapa segmen dalam ayat yang sama, serta rentang sumber penuh untuk referensi yang hanya memberi konteks. Karena itu, **tidak semua karakter di dalam rentang tersebut merupakan target pewarnaan**.

Format ini bukan pertukaran semantik mandiri yang lossless. Pada integrasi MuslimKit, segmen tepat, alternatif, dan durasi direkonstruksi menggunakan generator yang identitasnya dipatok, setelah kesamaan envelope diperiksa secara persis. Jangan mengasumsikan adanya `payload.annotations[].alternatives`: bidang tersebut bukan kontrak anotasi wire v1.

Konsumen lain yang belum memiliki rekonstruksi semantik yang cocok sebaiknya menampilkan informasi hukum dan referensi secara konservatif, bukan mewarnai seluruh rentang penutup sebagai satu hukum.

## Indeks teks, hash, dan rendering

### UTF-16 dan teks asli

Anotasi baru menggunakan indeks **UTF-16 half-open**: `[start, end)`, awal termasuk dan akhir tidak termasuk. Indeks ini bukan offset byte UTF-8, bukan jumlah code point Python, dan bukan jumlah glyph yang terlihat.

- JavaScript dan Kotlin menggunakan indeks string UTF-16, tetapi konsumen tetap harus memeriksa batas dan pasangan surrogate.
- Slice string Python biasa tidak secara umum setara dengan slice UTF-16.
- Huruf dasar beserta tanda gabungnya harus tetap utuh menurut `base-plus-marks-v1`.
- Jangan menjalankan `trim`, normalisasi Unicode, pengurutan ulang harakat, penggantian spasi, atau penambahan nomor ayat sebelum menerapkan rentang.
- Bentuk visual yang sama belum tentu mempunyai urutan Unicode atau hash yang sama.

### Aturan hash

Hash teks Arab dihitung dari UTF-8 **string asli**, tanpa newline tambahan. Hash payload dan katalog menggunakan JSON kanonis yang setara dengan:

```python
json.dumps(
    value,
    ensure_ascii=False,
    sort_keys=True,
    separators=(",", ":"),
    allow_nan=False,
).encode("utf-8")
```

Urutan array tetap dipertahankan. Hash katalog kanonis berbeda konsep dengan hash byte file fisik: perubahan indentasi dapat mengubah hash file tanpa mengubah hash objek kanonis.

Hash mendeteksi ketidakcocokan, **bukan tanda tangan digital, sertifikasi, atau bukti sumber tepercaya**. Identitas katalog/generator yang diharapkan harus berasal dari konfigurasi tepercaya milik konsumen; jangan sekadar mempercayai hash yang dikirim bersama envelope yang belum dipercaya.

### Overlap dan tampilan

`semantic-overlap` memungkinkan beberapa aturan berhubungan dengan bagian teks yang sama. Simpan rekaman semantik terpisah dari span visual dan gunakan kebijakan prioritas yang deterministik. Sediakan detail yang dapat diakses tanpa hanya mengandalkan warna.

Warna tajweed adalah konvensi aplikasi; tidak ada standar hex universal yang ditetapkan dataset. `display_role` mengelompokkan peran semantik, bukan perintah warna tertentu.

Jangan menumpuk `tajweed`, `tajweed_basic`, dan `tajweed_reference` begitu saja. Jika suatu integrasi mendukung impor yang benar-benar telah direview dan lolos validasi, impor tersebut dapat memiliki prioritas sesuai kebijakan aplikasi. Jika tidak, gunakan referensi yang valid, lalu fallback dasar yang valid. Keberadaan data lama tidak berarti data tersebut approved.

## Contoh pembacaan data

Contoh Python berikut dijalankan dari root repositori `islamic-json`. Contoh hanya membaca file, tidak memanggil API atau mengubah data.

```python
import hashlib
import json
from pathlib import Path

base = Path("library/holy-quran/ministry-of-religion-of-the-republic-of-indonesia")
number = 1
ayah = 1
surah = json.loads((base / "surah" / f"{number}.json").read_text(encoding="utf-8"))[str(number)]
arabic = surah["text"][str(ayah)]
reference = surah["tajweed_reference"][str(ayah)]

assert hashlib.sha256(arabic.encode("utf-8")).hexdigest() == reference["arabic_sha256"]
print(arabic)
print(surah["translations"]["id"]["text"][str(ayah)])
print(surah["translations"]["en"]["text"][str(ayah)])
print("Jumlah ayat:", int(surah["number_of_ayah"]))
```

Contoh mengambil substring UTF-16 dengan decoding ketat:

```python
def slice_utf16(text, start, end):
    encoded = text.encode("utf-16-le")
    if not (0 <= start <= end <= len(encoded) // 2):
        raise ValueError("Rentang UTF-16 di luar teks")
    return encoded[start * 2:end * 2].decode("utf-16-le", errors="strict")
```

Decoding ketat membantu menolak pasangan surrogate yang terpotong, tetapi **belum memvalidasi batas kelompok huruf dan harakat**, katalog, generator, konteks, ataupun makna highlight. Contoh ini bukan validator penuh atau renderer tajweed siap produksi.

## Validasi dan pembaruan

Sebelum menampilkan anotasi referensi:

1. Muat JSON tanpa mengubah teks sumber.
2. Periksa schema, versi, jalur bacaan, dan status dukungan konsumen.
3. Cocokkan identitas katalog dan generator dengan nilai yang dipatok dari sumber tepercaya.
4. Hitung ulang hash teks ayat pemilik dan hash payload kanonis.
5. Untuk **setiap** referensi, muat ayat terkait dan cocokkan hash teks lengkapnya.
6. Periksa rentang UTF-16, pasangan surrogate, batas huruf-harakat, dan kecocokan `exact`.
7. Resolusikan `rule_id` dan `citations` terhadap katalog yang cocok.
8. Terapkan konteks bacaan serta interpretasi semantik; jangan mengubah rentang penutup menjadi highlight otomatis.
9. Jika pemeriksaan gagal, jangan menampilkan instruksi yang tampak tervalidasi. Gunakan fallback yang juga lolos pemeriksaan atau tampilkan teks tanpa anotasi.

Skrip [validate_kemenag_surah.py](../../../scripts/validate_kemenag_surah.py) secara default memeriksa data; opsi `--apply` dapat memperbarui data. Baca implementasi dan opsi skrip sebelum menjalankannya. Pembaruan sumber adalah pekerjaan terpisah dari membaca dataset offline.

**Perubahan teks membuat anotasi yang terikat teks berpotensi kedaluwarsa.** Setelah pembaruan, jalankan regenerasi dan validasi seluruh dependensi yang relevan, termasuk referensi lintas ayat. Jangan mengganti nilai hash saja supaya anotasi lama tampak lolos. Perubahan katalog atau generator juga memerlukan evaluasi ulang identitas dan hasil anotasi.

## Snapshot dan batas cakupan

Angka berikut menjelaskan snapshot JSON yang didokumentasikan, bukan janji untuk semua versi mendatang:

| Ukuran | Nilai |
| --- | --- |
| Surah / ayat / juz | 114 / 6.236 / 30 |
| File JSON identitas | 117 |
| Entri aturan katalog | 42 |
| Rekaman ayat `tajweed_basic` | 6.236 |
| Envelope ayat `tajweed_reference` | 6.236 |
| Rentang legacy yang dipertahankan | 32.816 |

Identitas agregat JSON snapshot:

```text
6a4ffce6ef8e9d524d16fd1152ef261e32e71c4993687ef01a7348ae6ee3075d
```

Identitas tersebut adalah SHA-256 atas JSON ringkas dengan kunci terurut yang memetakan nama file relatif berseparator `/` ke SHA-256 byte asli masing-masing dari 117 file JSON. README tidak disertakan. Ini berbeda dengan `catalog_sha256`, yang dihitung atas objek katalog kanonis.

### Keterbatasan yang perlu diperhatikan

- Cakupan seluruh ayat dan teramatinya 42 keluarga hukum **bukan** bukti kelengkapan deteksi per kejadian.
- Pada 77:20, peleburan lengkap qaf ke kaf didukung; izin jalur untuk bentuk tidak lengkap diperselisihkan dan bentuk itu tidak diaktifkan.
- Pada 26:63, pelajaran utama memiliki perbedaan tentang ra saat berhenti. Instruksi otomatis khusus berhenti ditahan; alternatif saat menyambung tetap didukung.
- Sebagian materi utama idgham bagian 4–6 kosong, sehingga sumber tambahan digunakan dan dicatat.
- Definisi pelengkap tamkin yang sempit tidak secara eksplisit menyatakan jalur bacaan tertentu.
- Model berhenti berfokus pada sukun sederhana, bukan kurikulum lengkap rawm dan ishmam pada seluruh posisi waqaf.
- Tidak seluruh gambar pada materi pelajaran telah diaudit secara visual.
- Kasus leksikal yang ambigu diperlakukan konservatif: dapat dihilangkan dari deteksi otomatis atau dilaporkan, bukan dipaksakan menjadi instruksi pasti.
- Metadata sumber mentah, anotasi lama, dan referensi baru memiliki tujuan berbeda serta tidak saling mengesahkan.
- Sumber web dapat berubah atau tidak tersedia. Simpan atribusi dan catatan versi saat mendistribusikan snapshot.

Apabila menemukan masalah, catat nomor surah/ayat, teks asli, lapisan anotasi, ID aturan, versi katalog/generator, konteks bacaan, serta rujukan pendukung. Pisahkan laporan kesalahan teks, offset teknis, dan perbedaan pendapat bacaan agar perbaikannya dapat ditinjau dengan tepat.

