// ====== PENGATURAN AONECELL (ubah di sini saja) ======
window.AONE = {
  // Link tombol beli. Sementara diarahkan ke Lynk.id sampai payment gateway aktif.
  links: {
    gratis:    "https://lynk.id/aonecell",
    pemula:    "https://lynk.id/aonecell",
    siapkerja: "https://lynk.id/aonecell"
  },
  // Kontak yang tampil di halaman Kontak & kebijakan. GANTI dengan data asli.
  kontak: {
    email: "[email bisnis AoneCell]",
    wa:    "[nomor WhatsApp, contoh 62812xxxx]",
    jam:   "Senin–Sabtu, 09.00–17.00 WIB"
  }
};
document.addEventListener('DOMContentLoaded',()=>{
  document.querySelectorAll('[data-k]').forEach(el=>{el.textContent=AONE.kontak[el.dataset.k]});
  document.querySelectorAll('a[data-wa]').forEach(a=>{a.href='https://wa.me/'+AONE.kontak.wa.replace(/\D/g,'')});
  document.querySelectorAll('a[data-mail]').forEach(a=>{a.href='mailto:'+AONE.kontak.email});
});
