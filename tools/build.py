"""Generator halaman web AoneCell.
Jalankan:  python3 tools/build.py   (dari folder root repo)
Semua halaman .html di root dibuat ulang dari file ini.
"""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------- ikon (garis, gaya lucide) ----------
P = {
 "book": '<path d="M2 4h6a4 4 0 0 1 4 4v13a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v13a3 3 0 0 1 3-3h7z"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "checkc": '<circle cx="12" cy="12" r="10"/><path d="m8 12 3 3 5-6"/>',
 "bulb": '<path d="M9 18h6M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7c.6.5 1 1.3 1 2.3h6c0-1 .4-1.8 1-2.3A7 7 0 0 0 12 2z"/>',
 "trophy": '<path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0z"/><path d="M17 5h3v2a3 3 0 0 1-3 3M7 5H4v2a3 3 0 0 0 3 3"/>',
 "sheet": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18M9 3v18"/>',
 "zap": '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "layers": '<path d="m12 2 10 5-10 5L2 7z"/><path d="m2 17 10 5 10-5M2 12l10 5 10-5"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
 "gift": '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M19 12v9H5v-9"/><path d="M7.5 8a2.5 2.5 0 1 1 0-5C11 3 12 8 12 8s1-5 4.5-5a2.5 2.5 0 1 1 0 5"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
 "chat": '<path d="M21 12a8 8 0 0 1-11.6 7.1L3 21l1.9-6.4A8 8 0 1 1 21 12z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
 "target": '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
 "alert": '<path d="M12 9v4M12 17h.01"/><path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/>',
 "pen": '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
 "repeat": '<path d="m17 2 4 4-4 4"/><path d="M3 11v-1a4 4 0 0 1 4-4h14M7 22l-4-4 4-4"/><path d="M21 13v1a4 4 0 0 1-4 4H3"/>',
 "help": '<circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/>',
 "phone": '<rect x="5" y="2" width="14" height="20" rx="2"/><path d="M12 18h.01"/>',
 "star": '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
}
def ic(n, cls="ico"): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{P[n]}</svg>'

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Plus+Jakarta+Sans:wght@500;600;700;800&family=JetBrains+Mono:wght@600;700&display=swap" rel="stylesheet">')
NAV = [("index.html", "Beranda"), ("cara-belajar.html", "Cara Belajar"), ("materi.html", "Materi"), ("harga.html", "Harga"), ("faq.html", "FAQ")]

def page(fn, title, desc, body, mcta=True):
    nav = "".join(f'<a href="{h}"{" class=on" if h == fn else ""}>{t}</a>' for h, t in NAV)
    html = f'''<!doctype html>
<html lang="id"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="assets/promo-poster.jpg">
<meta name="theme-color" content="#03120C">{"<meta name=robots content=noindex>" if fn in ("admin.html","pesanan.html","checkout.html") else ""}<link rel="icon" href="assets/favicon.png">{FONTS}<link rel="stylesheet" href="styles.css"></head>
<body>
<header class="hdr"><div class="wrap">
<a class="brand" href="index.html"><img src="assets/logo.webp" alt="">Aone<b>Cell</b></a>
<button class="burger" aria-label="Menu" onclick="document.querySelector('.menu').classList.toggle('open')">{ic("menu")}</button>
<nav class="menu">{nav}<a class="btn btn-y btn-sm cta buy" data-paket="gratis" href="harga.html">{ic("gift")} Mulai Gratis</a></nav>
</div></header>
<main>
{body}
</main>
<footer class="ftr"><div class="wrap">
<div class="top">
<div><a class="brand" href="index.html" style="margin:0 0 12px"><img src="assets/logo.webp" alt="">Aone<b>Cell</b></a><p style="max-width:300px">Excel untuk Kerja. Ebook dan latihan Excel interaktif untuk pemula sampai siap kerja.</p></div>
<div><h4>Belajar</h4><a href="cara-belajar.html">Cara Belajar</a><a href="materi.html">Materi & Kurikulum</a><a href="faq.html">FAQ</a></div>
<div><h4>Paket</h4><a href="harga.html">Gratis · Level 1–2</a><a href="harga.html">Pemula · Level 1–7</a><a href="harga.html">Siap Kerja Admin</a></div>
<div><h4>Informasi</h4><a href="kontak.html">Kontak</a><a href="syarat.html">Syarat & Ketentuan</a><a href="privasi.html">Kebijakan Privasi</a><a href="refund.html">Kebijakan Refund</a></div>
</div>
<div class="bot"><span>© <span class="yr"></span> AoneCell</span><span>Microsoft Excel adalah merek dagang Microsoft Corporation. AoneCell tidak berafiliasi dengan Microsoft.</span></div>
</div></footer>
{'<div class="mcta"><span>Level 1–2 gratis</span><a class="btn btn-y btn-sm buy" data-paket="gratis" href="harga.html">' + ic("gift") + ' Ambil</a></div>' if mcta else ''}
<script src="config.js"></script>
<script>
document.querySelectorAll('.yr').forEach(e=>e.textContent=new Date().getFullYear());
document.querySelectorAll('.buy').forEach(a=>{{if(!window.AONE)return;const k=a.dataset.paket;if(AONE.mode==='web'){{a.href='checkout.html?paket='+k}}else{{const u=AONE.links[k];if(u){{a.href=u;a.target='_blank';a.rel='noopener'}}}}}});
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('on');io.unobserve(e.target)}}}}),{{threshold:.1}});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));
</script>
</body></html>'''
    open(os.path.join(ROOT, fn), "w").write(html)

def phero(crumb, eyebrow, h1, p):
    return f'''<section class="dark phero"><div class="wrap">
<div class="crumbs"><a href="index.html">Beranda</a><span>/</span><span>{crumb}</span></div>
<div style="margin-top:22px"><span class="eyebrow">{eyebrow}</span></div><h1>{h1}</h1><p>{p}</p></div></section>'''

def band(h, p, paket="gratis", label="Ambil Level 1–2 Gratis", icon="gift"):
    return f'''<section class="sec-sm" style="padding-bottom:0"><div class="wrap"><div class="band rv"><div><h2>{h}</h2><p>{p}</p></div>
<a class="btn btn-y buy" data-paket="{paket}" href="harga.html">{ic(icon)} {label}</a></div></div></section>'''

# ---------- DATA ----------
LEVELS = [
 (1,"Kenalan dengan Excel",60,20),(2,"Mengisi & Mengedit Data",70,22),(3,"Trik Cepat Kantor",70,18),(4,"Merapikan Tampilan",70,20),
 (5,"Rumus Pertama",80,19),(6,"Fungsi Dasar",80,16),(7,"Laporan Pertama",90,20),
 (8,"Tanda $: Mengunci Alamat",80,14),(9,"Mengurutkan & Memfilter",75,16),(10,"Tabel, Freeze & Nama",80,17),(11,"Membersihkan Teks",80,16),
 (12,"Teks Lanjut",85,16),(13,"Dropdown & Validasi",80,17),(14,"Conditional Formatting",70,17),(15,"Ujian Tahap 2",120,25),
 (16,"IF: Excel Mengambil Keputusan",80,17),(17,"IF Bertingkat, IFS, AND/OR",85,16),(18,"COUNTIF, SUMIF, AVERAGEIF",85,17),
 (19,"COUNTIFS, SUMIFS & Kawan",90,16),(20,"Membaca & Memperbaiki Error",75,17),(21,"Rekap Bertingkat",85,16),
 (22,"VLOOKUP & HLOOKUP",90,16),(23,"INDEX + MATCH",85,14),(24,"XLOOKUP & XMATCH",80,13),(25,"Tanggal & Jam",90,21),
 (26,"Angka Kantor",80,17),(27,"Ujian Tahap 3–4",150,25)]
TAHAP = [
 (1,"Fondasi",range(1,8),"Kenal layar Excel, mengisi data dengan benar, trik cepat, merapikan tampilan, rumus & fungsi dasar, sampai laporan pertama siap cetak."),
 (2,"Data Rapi",range(8,16),"Mengunci rumus dengan $, mengurutkan & memfilter, tabel, membersihkan teks berantakan, dropdown, dan pewarnaan otomatis."),
 (3,"Logika & Rekap",range(16,22),"Excel mengambil keputusan dengan IF, menghitung bersyarat dengan COUNTIF/SUMIF, membaca error, dan membuat rekap bertingkat."),
 (4,"Pencarian & Tanggal",range(22,28),"Mencari data antar tabel dengan VLOOKUP, INDEX-MATCH, XLOOKUP, mengolah tanggal & jam, serta angka-angka kantor."),
]
TOTAL_TASK = sum(l[3] for l in LEVELS)
TOTAL_HOUR = round(sum(l[2] for l in LEVELS) / 60)

XM = f'''<div class="xm"><div class="bar"><i></i><i></i><i></i>&nbsp;AoneCell_L18_Latihan.xlsx</div>
<div class="fx"><b>C4</b><span>=SUMIF(B:B,"Bekasi",D:D)</span></div>
<div class="tw"><table><tr><th></th><th>A</th><th>B</th><th>C</th></tr>
<tr><th>2</th><td><b>Tugas</b></td><td><b>Jawabanmu</b></td><td><b>Status</b></td></tr>
<tr><th>3</th><td>Total semua cabang</td><td class="in r">48.250.000</td><td class="ok">✔ Benar!</td></tr>
<tr><th>4</th><td>Total cabang Bekasi</td><td class="in r">12.400.000</td><td class="ok">✔ Benar!</td></tr>
<tr><th>5</th><td>Jumlah transaksi Depok</td><td class="in r">17</td><td class="bad">⚠ Pakai COUNTIF</td></tr>
<tr><th>6</th><td>Rata-rata Bogor</td><td class="in"></td><td style="color:#A3B0A9">–</td></tr>
</table></div></div>'''

# ================= BERANDA =================
home = f'''<section class="dark hero"><div class="wrap">
<div>
<span class="eyebrow">Seri Misi Admin Baru</span>
<h1>Kuasai Excel lewat <em>tugas kantor</em> beneran.</h1>
<p class="lead">Kamu berperan sebagai admin baru di Toko Maju Jaya. Setiap level berisi tugas dari atasan yang dikerjakan langsung di file Excel, dan jawabanmu <b style="color:#fff">dicek otomatis</b>.</p>
<div class="ctas"><a class="btn btn-y buy" data-paket="gratis" href="harga.html">{ic("gift")} Ambil Level 1–2 Gratis</a>
<a class="btn btn-ghost" href="cara-belajar.html">Lihat cara belajarnya {ic("arrow")}</a></div>
<div class="note">{ic("shield")} Sekali bayar, file jadi milikmu selamanya. Tanpa langganan.</div>
</div>
<div class="device">
<div class="scr"><video src="assets/promo.mp4" poster="assets/promo-poster.jpg" autoplay muted loop playsinline controls preload="metadata"></video></div>
<div class="chip" style="left:-70px;top:70px"><i style="background:#E7F4EC;color:#107C41">✔</i><div>Jawaban benar<small>dicek otomatis</small></div></div>
<div class="chip" style="right:-60px;bottom:90px"><i style="background:#FEF6D2">🏅</i><div>Naik pangkat<small>tiap level selesai</small></div></div>
</div>
</div></section>
<div class="wrap"><div class="stats rv">
<div><b>27</b><span>level siap dipelajari</span></div>
<div><b>{TOTAL_TASK}+</b><span>tugas latihan</span></div>
<div><b>±{TOTAL_HOUR} jam</b><span>materi terstruktur</span></div>
<div><b>Otomatis</b><span>cek jawaban di Excel</span></div>
</div></div>

<section class="sec"><div class="wrap">
<div class="head rv"><span class="eyebrow">Kenapa AoneCell</span><h2>Belajar yang benar-benar dipraktikkan</h2><p>Bukan sekadar menonton tutorial. Setiap konsep langsung dipakai menyelesaikan tugas kerja.</p></div>
<div class="cards c3">
<div class="card rv"><div class="ib">{ic("target")}</div><h3>Berbasis kasus kerja</h3><p>Rekap penjualan, data karyawan, stok gudang. Kasus yang memang ditemui admin setiap hari.</p></div>
<div class="card rv"><div class="ib">{ic("checkc")}</div><h3>Dicek otomatis</h3><p>File latihan menilai jawabanmu sendiri dan memberi petunjuk letak salahnya.</p></div>
<div class="card rv"><div class="ib">{ic("layers")}</div><h3>Bertahap & terarah</h3><p>Dari mengenal layar Excel sampai XLOOKUP, dengan urutan yang jelas.</p></div>
</div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap">
<div class="head rv"><span class="eyebrow">Jelajahi</span><h2>Mulai dari mana?</h2></div>
<div class="cards c3">
<a class="card rv" href="cara-belajar.html"><div class="ib">{ic("bulb")}</div><h3>Cara Belajar</h3><p>8 langkah di setiap level, cek otomatis, kuis, dan rapor.</p><span class="more">Pelajari {ic("arrow")}</span></a>
<a class="card rv" href="materi.html"><div class="ib">{ic("book")}</div><h3>Materi & Kurikulum</h3><p>Lihat 27 level di 4 tahap, lengkap dengan sampul tiap ebook.</p><span class="more">Lihat materi {ic("arrow")}</span></a>
<a class="card rv" href="harga.html"><div class="ib y">{ic("star")}</div><h3>Paket & Harga</h3><p>Mulai gratis, lalu pilih paket Pemula atau Siap Kerja Admin.</p><span class="more">Lihat harga {ic("arrow")}</span></a>
</div></div></section>
''' + band("Coba dulu, gratis.", "Level 1–2 lengkap dengan ebook dan file latihan. Kalau cocok, lanjutkan sampai siap kerja.")
page("index.html", "AoneCell · Belajar Excel dari Nol sampai Siap Kerja",
     "Belajar Microsoft Excel lewat tugas kantor nyata dengan ebook dan file latihan yang dicek otomatis. Level 1–2 gratis.", home)

# ================= CARA BELAJAR =================
S8 = [("cerita","Cerita","Tugas dari Pak Hendra membuka setiap level, jadi kamu tahu kenapa materinya penting.","#6366F1"),
      ("bulb","Konsep","Penjelasan singkat dengan perumpamaan sehari-hari dan gambar layar Excel.","#F59E0B"),
      ("sheet","Contoh","Langkah demi langkah, lengkap dengan tampilan hasilnya.","#0EA5E9"),
      ("pen","Latihan dibantu","Mengerjakan tugas dengan petunjuk di samping.","#16A34A"),
      ("target","Latihan sendiri","Tugas serupa tanpa contoh, untuk menguji pemahaman.","#10B981"),
      ("alert","Jebakan","Kesalahan yang paling sering terjadi dan cara menghindarinya.","#EF4444"),
      ("help","Kuis","Soal pilihan ganda dengan pembahasan di setiap jawaban.","#8B5CF6"),
      ("repeat","Ulangan","Mengulang materi level sebelumnya supaya tidak lupa.","#64748B")]
P.setdefault("cerita", P["chat"])
s8 = "".join(f'<div class="card rv"><span class="bar" style="background:{c}"></span><span class="n">0{i+1}</span><div class="ib" style="margin-top:12px;background:{c}1A;color:{c}">{ic(k)}</div><h3>{t}</h3><p>{d}</p></div>' for i,(k,t,d,c) in enumerate(S8))
cara = phero("Cara Belajar", "Metode", "Satu pola belajar, diulang di setiap level", "Kamu tidak perlu bingung harus mulai dari mana. Setiap level selalu punya 8 langkah yang sama, dari cerita sampai ulangan.") + f'''
<section class="sec"><div class="wrap">
<div class="head rv"><span class="eyebrow">8 langkah</span><h2>Isi setiap level</h2></div>
<div class="s8">{s8}</div></div></section>
<section class="sec" style="background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)"><div class="wrap split">
<div class="rv"><span class="eyebrow">Cek otomatis</span><div class="head" style="margin:0"><h2>Excel yang menilai jawabanmu</h2>
<p>Isi jawaban di sel kuning. Kolom status langsung berubah, tanpa perlu membuka kunci jawaban.</p></div>
<ul class="checks"><li>{ic("checkc")}<span><b>✔ Benar!</b> jika jawaban dan caranya tepat.</span></li>
<li>{ic("checkc")}<span><b>⚠ Petunjuk</b> yang menjelaskan letak salahnya, misalnya salah tanda atau lupa $.</span></li>
<li>{ic("checkc")}<span><b>Petunjuk bertahap</b> kalau masih buntu. Jawaban tidak langsung dibocorkan.</span></li>
<li>{ic("checkc")}<span>Lembar terkunci, hanya sel jawaban yang bisa diisi, jadi rumus pengecek tidak rusak.</span></li></ul></div>
<div class="rv">{XM}</div>
</div></section>
<section class="sec"><div class="wrap split">
<div class="rv"><img src="assets/isi-1.webp" alt="Contoh halaman ebook" style="border-radius:18px;box-shadow:var(--sh2);width:100%;max-width:380px;margin:0 auto" loading="lazy"></div>
<div class="rv"><span class="eyebrow">Progres</span><div class="head" style="margin:0"><h2>Kuis, rapor, dan pangkat</h2>
<p>Setiap file latihan punya lembar RAPOR yang merangkum tugas yang sudah benar dan nilai kuismu. Selesaikan tahap demi tahap dan naik pangkat sampai Excel Expert.</p></div>
<div class="ranks"><span class="on">Staf</span><span class="on">Staf Senior</span><span class="on">Supervisor</span><span class="on">Analis Junior</span><span>Analis</span><span>Manajer Data</span><span>Excel Expert</span></div>
<ul class="checks"><li>{ic("checkc")}<span>Kuis pilihan ganda dengan pembahasan tiap jawaban</span></li>
<li>{ic("checkc")}<span>Kartu ringkasan di akhir ebook untuk mengulang cepat</span></li>
<li>{ic("checkc")}<span>Bisa dibaca di HP, dipraktikkan di Excel laptop atau HP</span></li></ul></div>
</div></section>
''' + band("Rasakan sendiri cara belajarnya", "Level 1–2 gratis, lengkap dengan cek otomatis.")
page("cara-belajar.html", "Cara Belajar · AoneCell", "8 langkah belajar Excel di setiap level, cek jawaban otomatis, kuis, rapor, dan pangkat.", cara)

# ================= MATERI =================
tabs = "".join(f'<button class="tab{" on" if i==0 else ""}" data-t="{i}">Tahap {n}<small>{name} · L{r.start}–{r.stop-1}</small></button>' for i,(n,name,r,d) in enumerate(TAHAP))
panels = ""
for i,(n,name,r,d) in enumerate(TAHAP):
    lv = "".join(f'<div class="lv"><img src="assets/lv/l{l:02d}.webp" alt="Sampul Level {l}" loading="lazy"><div><small>LEVEL {l:02d}</small><b>{t}</b><em>±{m} menit · {k} tugas</em></div></div>' for (l,t,m,k) in LEVELS if l in r)
    mins = sum(m for (l,t,m,k) in LEVELS if l in r); tasks = sum(k for (l,t,m,k) in LEVELS if l in r)
    panels += f'''<div class="panel{" on" if i==0 else ""}" data-p="{i}"><div class="tinfo"><div><span class="eyebrow">Tahap {n}</span><h3 style="margin-top:8px">{name}</h3><p>{d}</p></div>
<div style="color:var(--mut);font-weight:700;font-size:14px">{len(r)} level · ±{round(mins/60)} jam · {tasks} tugas</div></div><div class="lvls">{lv}</div></div>'''
materi = phero("Materi", "Kurikulum", "27 level, 4 tahap, satu tujuan: siap kerja", "Setiap level terdiri dari satu ebook dan satu file latihan Excel interaktif. Pilih tahap untuk melihat isinya.") + f'''
<section class="sec"><div class="wrap">
<div class="tabs" role="tablist">{tabs}</div>{panels}
<div class="soonrow"><div><b>Tahap 5 · Analisis & Laporan</b>Level 28–34 · segera hadir</div><div><b>Tahap 6 · Profesional</b>Level 35–40 · segera hadir</div><div><b>Tahap 7 · Expert</b>Level 41–45 + Ensiklopedia · segera hadir</div></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
<div class="head rv"><span class="eyebrow">Intip isinya</span><h2>Ebook yang nyaman dibaca di HP</h2></div>
<div class="gal"><figure class="rv"><img src="assets/isi-1.webp" alt="" loading="lazy"><figcaption>Konsep + gambar layar</figcaption></figure>
<figure class="rv"><img src="assets/isi-2.webp" alt="" loading="lazy"><figcaption>Langkah demi langkah</figcaption></figure>
<figure class="rv"><img src="assets/isi-3.webp" alt="" loading="lazy"><figcaption>Rumus bersyarat</figcaption></figure>
<figure class="rv"><img src="assets/isi-4.webp" alt="" loading="lazy"><figcaption>Pencarian data</figcaption></figure></div>
</div></section>
<script>document.querySelectorAll('.tab').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.tab,.panel').forEach(e=>e.classList.remove('on'));b.classList.add('on');document.querySelector('.panel[data-p="'+b.dataset.t+'"]').classList.add('on')}})</script>
''' + band("Mulai dari Level 1, gratis", "Ebook + file latihan Level 1–2 bisa langsung kamu pakai hari ini.")
page("materi.html", "Materi & Kurikulum · AoneCell", "27 level belajar Excel dalam 4 tahap: Fondasi, Data Rapi, Logika & Rekap, Pencarian & Tanggal.", materi)

# ================= HARGA =================
def li(t, soon=False): return f'<li{" class=soon" if soon else ""}>{ic("clock" if soon else "check")}<span>{t}</span></li>'
harga = phero("Harga", "Paket", "Mulai gratis, lanjut saat kamu siap", "Sekali bayar, file jadi milikmu selamanya. Tidak ada langganan bulanan.") + f'''
<section class="sec"><div class="wrap">
<div class="plans">
<div class="plan rv"><h3>Gratis</h3><div class="for">Untuk mencoba cara belajarnya</div><div class="amt">Rp0</div><div class="once">gratis selamanya</div>
<ul>{li("Level 1–2: ebook + file latihan")}{li("Panduan mulai belajar")}{li("Cek jawaban otomatis")}{li("Kode diskon untuk paket berikutnya")}</ul>
<a class="btn btn-line buy" data-paket="gratis" href="#">{ic("gift")} Ambil Gratis</a></div>
<div class="plan best rv"><span class="badge">PALING LENGKAP</span><h3>Siap Kerja Admin</h3><div class="for">Level 1–27 · Tahap 1–4</div><div class="amt">Rp149.000</div><div class="once">sekali bayar</div>
<ul>{li("27 ebook + 27 file latihan interaktif")}{li(f"{TOTAL_TASK}+ tugas, kuis & rapor tiap level")}{li("IF, SUMIF, VLOOKUP, INDEX-MATCH, XLOOKUP")}{li("2 ujian tahap untuk mengukur kemampuan")}{li("Bonus menyusul: Kelas Profesi & Simulasi Tes Kerja", True)}</ul>
<a class="btn btn-y buy" data-paket="siapkerja" href="#">Beli Siap Kerja Admin {ic("arrow")}</a></div>
<div class="plan rv"><h3>Pemula</h3><div class="for">Level 1–7 · Tahap Fondasi</div><div class="amt">Rp49.000</div><div class="once">sekali bayar</div>
<ul>{li("7 ebook + 7 file latihan interaktif")}{li("Input data, format, rumus & fungsi dasar")}{li("Laporan pertama siap cetak")}{li("Kuis & rapor tiap level")}</ul>
<a class="btn btn-g buy" data-paket="pemula" href="#">Beli Pemula {ic("arrow")}</a></div>
</div>
<div class="soonrow"><div><b>Analis & Laporan</b>Level 28–40 · segera hadir</div><div><b>Expert</b>Level 41–45 + Ensiklopedia · segera hadir</div><div><b>Komplit</b>Semua level · segera hadir</div></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
<div class="head rv"><span class="eyebrow">Bandingkan</span><h2>Perbandingan paket</h2></div>
<div class="tw rv"><table class="cmp"><thead><tr><th>Fitur</th><th>Gratis</th><th>Pemula</th><th>Siap Kerja</th></tr></thead><tbody>
<tr><td>Jumlah level</td><td>2</td><td>7</td><td><b>27</b></td></tr>
<tr><td>Ebook PDF + file latihan Excel</td><td class="y">✓</td><td class="y">✓</td><td class="y">✓</td></tr>
<tr><td>Cek jawaban otomatis</td><td class="y">✓</td><td class="y">✓</td><td class="y">✓</td></tr>
<tr><td>Rumus & fungsi dasar (SUM, AVERAGE, …)</td><td class="n">–</td><td class="y">✓</td><td class="y">✓</td></tr>
<tr><td>Filter, tabel, dropdown, membersihkan data</td><td class="n">–</td><td class="n">–</td><td class="y">✓</td></tr>
<tr><td>IF, COUNTIF, SUMIF</td><td class="n">–</td><td class="n">–</td><td class="y">✓</td></tr>
<tr><td>VLOOKUP, INDEX-MATCH, XLOOKUP</td><td class="n">–</td><td class="n">–</td><td class="y">✓</td></tr>
<tr><td>Ujian tahap</td><td class="n">–</td><td class="n">–</td><td class="y">✓</td></tr>
</tbody></table></div>
<div class="head c rv" style="margin:56px auto 18px"><h2 style="font-size:24px">Metode pembayaran</h2></div>
<div class="pay rv"><span>QRIS</span><span>GoPay</span><span>OVO</span><span>DANA</span><span>ShopeePay</span><span>Transfer Bank / VA</span></div>
<p class="rv" style="text-align:center;color:var(--mut);margin-top:14px;font-size:14px">File dikirim otomatis setelah pembayaran berhasil. Ada pertanyaan? Lihat <a href="faq.html">FAQ</a> atau <a href="kontak.html">hubungi kami</a>.</p>
</div></section>'''
page("harga.html", "Paket & Harga · AoneCell", "Paket belajar Excel AoneCell: Gratis, Pemula Rp49.000, dan Siap Kerja Admin Rp149.000. Sekali bayar.", harga)

# ================= FAQ =================
FAQ = [("Tentang materi", [
  ("Saya benar-benar nol, bisa ikut?", "Bisa. Level 1 dimulai dari mengenal layar Excel, sel, kolom, dan baris. Semua istilah dijelaskan dengan bahasa sehari-hari."),
  ("Berapa lama sampai selesai?", f"Total materi Level 1–27 sekitar ±{TOTAL_HOUR} jam. Dengan 1 level per hari, paket Siap Kerja bisa selesai dalam sekitar sebulan."),
  ("Apakah materinya dipakai di dunia kerja?", "Ya. Semua tugas diambil dari pekerjaan admin sehari-hari: rekap penjualan, data karyawan, stok, dan laporan."),
  ("Apakah ada sertifikat?", "Setiap level punya rapor dan pangkat di file latihannya sebagai bukti progres belajar.")]),
 ("Perangkat", [
  ("Perlu Excel versi apa?", "Disarankan Microsoft Excel 2016 ke atas atau Microsoft 365. Beberapa rumus baru (misalnya XLOOKUP) butuh Excel 2021/365, dan selalu ada cara alternatifnya di ebook."),
  ("Bisa dikerjakan di HP?", "Ebook nyaman dibaca di HP. Latihan bisa dikerjakan di aplikasi Excel HP, tetapi lebih nyaman di laptop."),
  ("Bisa pakai Google Sheets?", "Sebagian besar materi bisa, tetapi file latihan dirancang untuk Microsoft Excel. Fitur cek otomatis paling akurat di Excel.")]),
 ("Pembelian", [
  ("Bagaimana cara menerima file?", "Setelah pembayaran berhasil, link download langsung dikirim otomatis. Kamu bisa download ulang kapan saja."),
  ("Bayarnya pakai apa?", "QRIS, e-wallet (GoPay, OVO, DANA, ShopeePay), dan transfer bank/Virtual Account."),
  ("Apakah bayar bulanan?", "Tidak. Sekali bayar, file jadi milikmu selamanya."),
  ("Bisa upgrade dari Pemula ke Siap Kerja?", "Bisa. Hubungi kami lewat halaman Kontak untuk info harga upgrade."),
  ("Kalau file tidak bisa dibuka?", "Hubungi kami. Kami bantu sampai bisa, atau kirim ulang filenya. Lihat juga Kebijakan Refund.")])]
fq = "".join(f'<div class="fgroup rv"><h3>{g}</h3><div class="faq">' + "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items) + '</div></div>' for g,items in FAQ)
faq = phero("FAQ", "Bantuan", "Pertanyaan yang sering ditanyakan", "Belum menemukan jawabannya? Hubungi kami lewat halaman Kontak.") + f'<section class="sec"><div class="wrap">{fq}</div></section>' + band("Masih ragu?", "Coba Level 1–2 dulu. Gratis, tanpa kartu kredit.")
page("faq.html", "FAQ · AoneCell", "Jawaban untuk pertanyaan seputar materi, perangkat, dan pembelian paket AoneCell.", faq)


# ================= CHECKOUT & PESANAN =================
checkout = phero("Checkout", "Pembayaran", "Selesaikan pesananmu", "Isi data di bawah, lalu pilih metode pembayaran. File langsung bisa diunduh setelah pembayaran berhasil.") + f"""
<section class="sec"><div class="wrap split" style="align-items:start">
<form id="f" class="card" style="padding:30px" novalidate>
<h3 style="margin:0 0 18px">Data pembeli</h3>
<label class="fl">Paket<select name="paket" id="paket"><option value="gratis">Gratis · Level 1–2 · Rp0</option><option value="pemula">Pemula · Level 1–7 · Rp49.000</option><option value="siapkerja">Siap Kerja Admin · Level 1–27 · Rp149.000</option></select></label>
<label class="fl">Nama lengkap<input name="nama" required autocomplete="name" placeholder="Nama kamu"></label>
<label class="fl">Email<input name="email" type="email" required autocomplete="email" placeholder="nama@email.com"></label>
<label class="fl">Nomor WhatsApp <span style="color:var(--mut);font-weight:500">(link file dikirim ke sini)</span><input name="wa" inputmode="tel" autocomplete="tel" placeholder="08xxxxxxxxxx"></label>
<label class="ck"><input type="checkbox" id="agree" required> Saya menyetujui <a href="syarat.html" target="_blank">Syarat & Ketentuan</a> dan <a href="refund.html" target="_blank">Kebijakan Refund</a>.</label>
<p id="err" class="err"></p>
<button class="btn btn-y" id="go" type="submit" style="width:100%;margin-top:8px">{ic("shield")} <span id="gol">Lanjut ke Pembayaran</span></button>
<p style="color:var(--mut);font-size:13px;margin-top:12px;text-align:center">Pembayaran via QRIS: bisa dari DANA, GoPay, OVO, ShopeePay, atau m-banking.</p>
</form>
<div class="card" style="padding:30px;position:sticky;top:90px">
<h3 style="margin:0 0 14px">Ringkasan</h3>
<div id="sum" style="display:flex;justify-content:space-between;gap:12px;font-weight:700;padding:14px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)"><span id="sn"></span><span id="sp"></span></div>
<ul class="checks" style="margin-top:18px"><li>{ic("checkc")}<span>Link file tampil di halaman pesanan & dikirim ke WhatsApp setelah pembayaran dikonfirmasi</span></li>
<li>{ic("checkc")}<span>Simpan <b>kode pesanan</b> untuk download ulang kapan saja</span></li>
<li>{ic("checkc")}<span>Sekali bayar, tanpa langganan</span></li></ul>
</div>
</div></section>
<script>
const NM={{gratis:['Gratis · Level 1–2','Rp0'],pemula:['Pemula · Level 1–7','Rp49.000'],siapkerja:['Siap Kerja Admin · Level 1–27','Rp149.000']}};
const sel=document.getElementById('paket');const q=new URLSearchParams(location.search).get('paket');if(NM[q])sel.value=q;
function upd(){{const v=NM[sel.value];sn.textContent=v[0];sp.textContent=v[1];gol.textContent=sel.value==='gratis'?'Ambil Gratis':'Lanjut ke Pembayaran'}}sel.onchange=upd;upd();
f.onsubmit=async e=>{{e.preventDefault();err.textContent='';
 const d=Object.fromEntries(new FormData(f));if(!agree.checked){{err.textContent='Centang persetujuan Syarat & Ketentuan dulu.';return}}
 go.disabled=true;gol.textContent='Memproses…';
 try{{const ep=(window.AONE&&AONE.mode==='dana')?'/api/dana-order':'/api/checkout';const r=await fetch(ep,{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}});const j=await r.json();
  if(!r.ok)throw new Error(j.error||'Gagal');
  try{{localStorage.setItem('aone_last_order',j.order_id)}}catch(_){{}}
  location.href=(j.free||!j.redirect_url)?'pesanan.html?order_id='+j.order_id:j.redirect_url;
 }}catch(x){{err.textContent=x.message+'. Coba lagi atau hubungi kami.';go.disabled=false;upd()}}}};
</script>"""
page("checkout.html", "Checkout · AoneCell", "Checkout paket belajar Excel AoneCell.", checkout, mcta=False)

pesanan = phero("Pesanan", "Pesanan", "Status pesanan & download", "Masukkan kode pesanan untuk melihat status dan mengunduh file.") + f"""
<section class="sec"><div class="wrap" style="max-width:760px">
<form id="cf" class="card" style="display:flex;gap:10px;flex-wrap:wrap;padding:18px">
<input id="oid" class="inp" placeholder="Kode pesanan, contoh AD-SK-XXXXXXXXXX" style="flex:1;min-width:220px;margin:0">
<button class="btn btn-g" type="submit">Cek Pesanan</button></form>
<div id="out" style="margin-top:20px"></div>
</div></section>
<script>
const out=document.getElementById('out'),oid=document.getElementById('oid');
const rp=n=>'Rp'+Number(n).toLocaleString('id-ID');
let q=new URLSearchParams(location.search).get('order_id');if(!q){{try{{q=localStorage.getItem('aone_last_order')}}catch(_){{}}}}
let timer,tries=0;
function dl(j,id){{const L=(j.links||[]).map(l=>`<a class="btn btn-g" href="${{l.url}}" target="_blank" rel="noopener" style="width:100%;justify-content:space-between">${{l.label}} <span>⬇</span></a>`).join('')||'<p>Link sedang disiapkan. Hubungi kami.</p>';
 return `<div class="card"><span class="eyebrow">Pembayaran diterima</span><h3 style="margin:10px 0 4px">${{j.paket}}</h3>
 <p>Kode pesanan: <b class="mono">${{id}}</b>. Simpan kode ini untuk download ulang kapan saja.</p>
 <div style="display:grid;gap:10px;margin-top:18px">${{L}}</div>
 <p style="margin-top:16px;font-size:14px">Mulai dari file <b>00_MULAI_DI_SINI</b>. Butuh bantuan? <a href="kontak.html">Hubungi kami</a>.</p></div>`}}
function waAdmin(j){{const n=(window.AONE&&AONE.kontak.wa||'').replace(/\\D/g,'');return 'https://wa.me/'+n+'?text='+encodeURIComponent(`Halo AoneCell, saya sudah bayar pesanan ${{j.id}} sebesar ${{rp(j.total)}}. Berikut bukti pembayarannya:`)}}
function bayar(j){{
 if(j.status==='reject')return `<div class="card"><span class="eyebrow" style="color:#C2410C">Pembayaran tidak ditemukan</span><h3 style="margin:10px 0">${{j.paket}}</h3><p>Kami belum menemukan pembayaran ${{rp(j.total)}}. Kalau kamu sudah membayar, kirim bukti transfer ke kami.</p><a class="btn btn-g" href="${{waAdmin(j)}}" target="_blank" rel="noopener" style="margin-top:14px">Kirim bukti via WhatsApp</a></div>`;
 const wait=j.claimed?`<div class="note-ok">⏳ <b>Menunggu konfirmasi admin.</b> Halaman ini akan berubah otomatis begitu pembayaranmu dikonfirmasi. Kamu juga akan dikirimi link lewat WhatsApp.</div>
  <a class="btn btn-line" href="${{waAdmin(j)}}" target="_blank" rel="noopener" style="width:100%;margin-top:12px">Kirim bukti bayar via WhatsApp (opsional)</a>`
  :`<button class="btn btn-y" id="paid" style="width:100%;margin-top:18px">✔ Saya sudah bayar</button>`;
 return `<div class="card pay-card"><span class="eyebrow">Menunggu pembayaran</span><h3 style="margin:10px 0 2px">${{j.paket}}</h3>
 <p style="color:var(--mut);font-size:14px">Kode pesanan: <b class="mono">${{j.id}}</b></p>
 <div class="amtbox"><small>Bayar PERSIS sebesar</small><b>${{rp(j.total)}}</b><button class="btn btn-sm btn-line" id="cp">Salin nominal</button></div>
 <p class="warn">⚠ Nominal harus sama persis sampai 3 angka terakhir, supaya pembayaranmu bisa kami kenali.</p>
 <img src="assets/qris-dana.png" alt="QRIS AoneCell" class="qris" onerror="this.outerHTML='<p class=warn>Gambar QRIS belum dipasang. Hubungi kami.</p>'">
 <ol class="howpay"><li>Buka aplikasi pembayaran apa saja yang mendukung <b>QRIS</b> (DANA, GoPay, OVO, ShopeePay, m-banking).</li><li>Scan QR di atas (atau screenshot lalu upload dari galeri).</li><li>Masukkan nominal <b>${{rp(j.total)}}</b>, lalu bayar.</li><li>Kembali ke sini dan tekan <b>Saya sudah bayar</b>.</li></ol>${{wait}}</div>`}}
async function cek(id,post){{clearTimeout(timer);if(!post&&!out.innerHTML)out.innerHTML='<div class="card">Mengecek pesanan…</div>';
 try{{const isD=id.toUpperCase().startsWith('AD-');const url=(isD?'/api/dana-status?id=':'/api/order?id=')+encodeURIComponent(id);
  const r=await fetch(url,{{method:post?'POST':'GET'}});const j=await r.json();if(!r.ok)throw new Error(j.error||'Gagal');
  try{{localStorage.setItem('aone_last_order',id)}}catch(_){{}}
  if(j.paid){{out.innerHTML=dl(j,id);return}}
  if(isD){{out.innerHTML=bayar(j);
   const b=document.getElementById('paid');if(b)b.onclick=()=>{{b.disabled=true;b.textContent='Mengirim…';cek(id,true)}};
   const c=document.getElementById('cp');if(c)c.onclick=()=>{{navigator.clipboard&&navigator.clipboard.writeText(String(j.total));c.textContent='Tersalin ✔'}};
   if(j.status==='pending'&&tries++<360)timer=setTimeout(()=>cek(id),10000);return}}
  const st={{pending:'Menunggu pembayaran',expire:'Kedaluwarsa',cancel:'Dibatalkan',deny:'Ditolak'}}[j.status]||j.status;
  out.innerHTML=`<div class="card"><span class="eyebrow">${{st}}</span><h3 style="margin:10px 0 4px">${{j.paket}}</h3><p>Halaman ini mengecek otomatis.</p></div>`;
  if(j.status==='pending'&&tries++<60)timer=setTimeout(()=>cek(id),5000);
 }}catch(x){{out.innerHTML=`<div class="card"><b>${{x.message}}</b><p>Periksa kembali kode pesananmu, atau <a href="kontak.html">hubungi kami</a>.</p></div>`}}}}
document.getElementById('cf').onsubmit=e=>{{e.preventDefault();if(oid.value.trim()){{tries=0;out.innerHTML='';cek(oid.value.trim())}}}};
if(q){{oid.value=q;cek(q)}}
</script>"""
page("pesanan.html", "Pesanan · AoneCell", "Cek status pesanan dan download file AoneCell.", pesanan, mcta=False)


admin = f"""<section class="sec"><div class="wrap">
<div class="tinfo"><div><span class="eyebrow">Admin</span><h1 style="font-size:34px;margin-top:8px">Pesanan masuk</h1></div>
<div style="display:flex;gap:8px;flex-wrap:wrap"><button class="btn btn-sm btn-line" data-f="pending">Menunggu</button><button class="btn btn-sm btn-line" data-f="paid">Lunas</button><button class="btn btn-sm btn-line" data-f="all">Semua</button><button class="btn btn-sm btn-g" id="rf">↻ Muat ulang</button></div></div>
<form id="lg" class="card" style="max-width:420px;display:none"><label class="fl">Password admin<input id="pw" type="password" autocomplete="current-password"></label><button class="btn btn-g" style="width:100%">Masuk</button><p id="le" class="err"></p></form>
<div id="ls" style="display:grid;gap:12px"></div>
</div></section>
<script>
const rp=n=>'Rp'+Number(n).toLocaleString('id-ID');let K='';try{{K=sessionStorage.getItem('aone_admin')||''}}catch(_){{}}
let F='pending',DATA=null;
async function api(m,b){{const r=await fetch('/api/admin',{{method:m,headers:{{'x-admin-key':K,'Content-Type':'application/json'}},body:b?JSON.stringify(b):undefined}});const j=await r.json();if(r.status===401){{lg.style.display='block';ls.innerHTML='';throw new Error(j.error)}}if(!r.ok)throw new Error(j.error);return j}}
function waMsg(o,site){{return 'https://wa.me/'+o.wa+'?text='+encodeURIComponent(`Halo ${{o.nama}}, pembayaran ${{rp(o.total)}} untuk *${{o.paketNama}}* sudah kami terima. Terima kasih!\\n\\nDownload file di sini:\\n${{site}}/pesanan.html?order_id=${{o.id}}\\n\\nSimpan kode pesanan *${{o.id}}* untuk download ulang kapan saja. Mulai dari file 00_MULAI_DI_SINI ya 😊\\n\\n- AoneCell`)}}
function render(){{if(!DATA)return;const L=DATA.orders.filter(o=>F==='all'||o.status===F);
 ls.innerHTML=L.length?L.map(o=>`<div class="card adm ${{o.status}}"><div class="row"><div><b class="big">${{rp(o.total)}}</b> <span class="pill ${{o.status}}">${{{{pending:o.claimed?'Mengaku sudah bayar':'Belum bayar',paid:'Lunas',reject:'Ditolak'}}[o.status]}}</span>
 <div>${{o.nama}} · <a href="https://wa.me/${{o.wa}}" target="_blank">${{o.wa}}</a> · ${{o.email}}</div><small>${{o.paketNama}} · ${{new Date(o.t).toLocaleString('id-ID')}} · <span class="mono">${{o.id}}</span></small></div>
 <div class="acts">${{o.status!=='paid'?`<button class="btn btn-sm btn-g" data-a="paid" data-id="${{o.id}}">✔ Konfirmasi lunas</button>`:`<a class="btn btn-sm btn-y" target="_blank" href="${{waMsg(o,DATA.site)}}">Kirim link via WA</a>`}}
 ${{o.status==='pending'?`<button class="btn btn-sm btn-line" data-a="reject" data-id="${{o.id}}">Tolak</button>`:''}}${{o.status!=='pending'?`<button class="btn btn-sm btn-line" data-a="pending" data-id="${{o.id}}">Batalkan status</button>`:''}}</div></div></div>`).join(''):'<div class="card">Tidak ada pesanan.</div>';
 ls.querySelectorAll('[data-a]').forEach(b=>b.onclick=async()=>{{if(b.dataset.a==='paid'&&!confirm('Pastikan uang '+b.closest('.adm').querySelector('.big').textContent+' sudah masuk DANA. Konfirmasi?'))return;b.disabled=true;
  try{{const j=await api('POST',{{id:b.dataset.id,action:b.dataset.a}});await load();if(b.dataset.a==='paid'){{const o=DATA.orders.find(x=>x.id===b.dataset.id);if(o)window.open(waMsg(o,DATA.site),'_blank')}}}}catch(e){{alert(e.message);b.disabled=false}}}})}}
async function load(){{try{{DATA=await api('GET');lg.style.display='none';render()}}catch(e){{if(!K)lg.style.display='block';else ls.innerHTML='<div class="card err">'+e.message+'</div>'}}}}
lg.onsubmit=e=>{{e.preventDefault();K=pw.value;try{{sessionStorage.setItem('aone_admin',K)}}catch(_){{}}load()}};
document.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>{{F=b.dataset.f;render()}});rf.onclick=load;
if(K)load();else lg.style.display='block';setInterval(()=>{{if(K&&document.visibilityState==='visible')load()}},30000);
</script>"""
page("admin.html", "Admin · AoneCell", "Admin", admin, mcta=False)

# ================= KONTAK & LEGAL =================
kontak = phero("Kontak", "Hubungi kami", "Ada yang bisa kami bantu?", "Pertanyaan produk, kendala download, atau kerja sama.") + f'''
<section class="sec"><div class="wrap">
<div class="cards c2" style="max-width:820px">
<div class="card"><div class="ib">{ic("chat")}</div><h3>WhatsApp</h3><p><span data-k="wa"></span></p><a class="btn btn-g" data-wa href="#" target="_blank" rel="noopener" style="margin-top:16px">{ic("chat")} Chat WhatsApp</a></div>
<div class="card"><div class="ib">{ic("mail")}</div><h3>Email</h3><p><span data-k="email"></span></p><a class="btn btn-line" data-mail href="#" style="margin-top:16px">{ic("mail")} Kirim Email</a></div>
</div>
<div class="legal" style="margin-top:30px"><p><b>Jam layanan:</b> <span data-k="jam"></span></p>
<p><b>Nama usaha:</b> AoneCell (usaha perorangan) · produk digital edukasi Microsoft Excel.</p>
<p>Untuk kendala pesanan, sertakan nama, email pemesanan, dan kode pesanan agar bisa kami bantu lebih cepat.</p></div>
</div></section>'''
page("kontak.html", "Kontak · AoneCell", "Hubungi AoneCell untuk pertanyaan produk, kendala download, atau kerja sama.", kontak, mcta=False)

LEGAL = {
"syarat.html": ("Syarat & Ketentuan", '''<p>Dengan membeli atau mengunduh produk AoneCell, kamu menyetujui syarat berikut.</p>
<h2>1. Tentang AoneCell</h2><p>AoneCell adalah usaha perorangan yang menjual produk digital edukasi Microsoft Excel berupa ebook (PDF) dan file latihan Excel (.xlsx).</p>
<h2>2. Produk & pengiriman</h2><ul><li>Semua produk berbentuk digital. Tidak ada pengiriman barang fisik.</li><li>Link download dikirim otomatis setelah pembayaran berhasil dikonfirmasi.</li><li>Jika dalam 1×24 jam file belum diterima, hubungi kami melalui halaman <a href="kontak.html">Kontak</a>.</li></ul>
<h2>3. Harga & pembayaran</h2><ul><li>Harga tercantum dalam Rupiah dan dapat berubah sewaktu-waktu. Perubahan tidak berlaku untuk pesanan yang sudah dibayar.</li><li>Pembayaran diproses oleh penyedia pembayaran pihak ketiga yang resmi.</li></ul>
<h2>4. Lisensi penggunaan</h2><ul><li>Produk dilisensikan untuk <b>pemakaian pribadi</b> pembeli.</li><li>Dilarang menjual ulang, membagikan, mengunggah ke grup/situs publik, atau mengklaim produk sebagai milik sendiri.</li><li>Penggunaan untuk pelatihan kelompok atau perusahaan memerlukan izin tertulis dari AoneCell.</li></ul>
<h2>5. Hak cipta</h2><p>Seluruh isi produk (teks, desain, ilustrasi, karakter, dan file latihan) adalah hak cipta AoneCell. Microsoft Excel adalah merek dagang Microsoft Corporation, dan AoneCell tidak berafiliasi dengan Microsoft.</p>
<h2>6. Batasan tanggung jawab</h2><p>Produk dibuat untuk tujuan belajar. Hasil belajar bergantung pada usaha masing-masing pengguna. AoneCell tidak menjamin hasil tertentu seperti diterima kerja.</p>
<h2>7. Perubahan syarat</h2><p>Syarat ini dapat diperbarui sewaktu-waktu. Versi terbaru selalu tersedia di halaman ini.</p>
<h2>8. Kontak</h2><p>Email: <span data-k="email"></span> · WhatsApp: <span data-k="wa"></span></p>'''),
"privasi.html": ("Kebijakan Privasi", '''<p>AoneCell menghargai privasimu. Halaman ini menjelaskan data apa yang kami kumpulkan dan bagaimana kami menggunakannya.</p>
<h2>1. Data yang kami kumpulkan</h2><ul><li>Nama, alamat email, dan nomor WhatsApp yang kamu isi saat memesan.</li><li>Data transaksi (produk, nominal, waktu, status pembayaran).</li><li>Kami <b>tidak</b> menyimpan data kartu atau rekening. Pembayaran diproses langsung oleh penyedia pembayaran.</li></ul>
<h2>2. Kegunaan data</h2><ul><li>Mengirim produk dan link download.</li><li>Membantu jika ada kendala pesanan.</li><li>Mengirim info produk atau promo AoneCell. Kamu bisa berhenti kapan saja dengan membalas "STOP".</li></ul>
<h2>3. Berbagi data</h2><p>Kami tidak menjual data pribadimu. Data hanya dibagikan ke penyedia layanan yang dibutuhkan untuk memproses pesanan (penyedia pembayaran, hosting, dan pengiriman email).</p>
<h2>4. Penyimpanan & keamanan</h2><p>Data disimpan selama diperlukan untuk layanan dan kewajiban hukum, dan dilindungi dengan langkah keamanan yang wajar.</p>
<h2>5. Hakmu</h2><p>Kamu dapat meminta salinan, perbaikan, atau penghapusan data pribadimu dengan menghubungi kami.</p>
<h2>6. Kontak</h2><p>Email: <span data-k="email"></span> · WhatsApp: <span data-k="wa"></span></p>'''),
"refund.html": ("Kebijakan Refund", '''<p>Karena produk AoneCell berbentuk digital dan langsung dapat diunduh, berlaku ketentuan berikut.</p>
<h2>1. Refund dapat diberikan jika</h2><ul><li>Kamu terkena <b>tagihan ganda</b> untuk pesanan yang sama.</li><li>File <b>rusak atau tidak bisa dibuka</b> dan kami tidak berhasil memperbaikinya atau mengirim ulang dalam 3×24 jam.</li><li>Produk yang diterima <b>tidak sesuai</b> dengan deskripsi paket yang dibeli.</li></ul>
<h2>2. Refund tidak dapat diberikan jika</h2><ul><li>Alasan berubah pikiran setelah file berhasil diunduh.</li><li>Perangkat tidak memiliki Microsoft Excel atau aplikasi yang sesuai (lihat FAQ).</li><li>Paket gratis.</li></ul>
<h2>3. Cara mengajukan</h2><ol><li>Hubungi kami maksimal <b>7 hari</b> setelah pembelian.</li><li>Sertakan nama, email pemesanan, kode pesanan/bukti bayar, dan penjelasan masalah.</li><li>Kami tanggapi dalam 2×24 jam kerja. Jika disetujui, dana dikembalikan ke metode pembayaran semula dalam 3–14 hari kerja, sesuai proses penyedia pembayaran.</li></ol>
<h2>4. Kontak</h2><p>Email: <span data-k="email"></span> · WhatsApp: <span data-k="wa"></span></p>'''),
}
for fn,(t,b) in LEGAL.items():
    page(fn, f"{t} · AoneCell", f"{t} AoneCell.", phero(t, "Informasi", t, "Terakhir diperbarui: 30 November 2026") + f'<section class="sec"><div class="wrap legal">{b}</div></section>', mcta=False)
print("built", TOTAL_TASK, TOTAL_HOUR)
