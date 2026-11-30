# AoneCell Web

Website jualan AoneCell: ebook dan latihan Excel interaktif.

## Halaman
- `index.html` Beranda · `cara-belajar.html` · `materi.html` · `harga.html` · `faq.html`
- `kontak.html`, `syarat.html`, `privasi.html`, `refund.html` (wajib untuk verifikasi payment gateway)

## Mengubah isi
- Link tombol beli & data kontak: **`config.js`**
- Teks/halaman: edit `tools/build.py`, lalu jalankan `python3 tools/build.py`
- Tampilan: `styles.css`

Setiap push ke `main` otomatis tayang di Vercel.
