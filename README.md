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

## Pembayaran otomatis (Midtrans)
Isi Environment Variables di Vercel (Project → Settings → Environment Variables):

| Nama | Isi |
|---|---|
| `MIDTRANS_SERVER_KEY` | Server Key dari dashboard Midtrans |
| `MIDTRANS_PRODUCTION` | `false` untuk uji coba (sandbox), `true` untuk jualan sungguhan |
| `LINKS_GRATIS` | `Judul|https://link ;; Judul 2|https://link2` |
| `LINKS_PEMULA` | sama formatnya |
| `LINKS_SIAPKERJA` | sama formatnya |

Payment Notification URL di Midtrans: `https://ALAMAT-WEB/api/notify`.
Setelah semua terisi, ubah `mode: "web"` di `config.js`.

## Pembayaran QRIS DANA (konfirmasi manual)
1. Simpan gambar QRIS di `assets/qris-dana.png`.
2. Vercel → Storage / Marketplace → tambahkan **Upstash Redis** (gratis), sambungkan ke project (env `KV_REST_API_URL` & `KV_REST_API_TOKEN` terisi otomatis).
3. Tambah env `ADMIN_PASSWORD` (minimal 8 karakter) dan `LINKS_*`.
4. Ubah `mode: "dana"` di `config.js` dan isi nomor WA admin.
5. Halaman admin: `/admin.html`.
