// ====== PENGATURAN AONECELL (ubah di sini saja) ======
window.AONE = {
  // "lynk" = tombol beli ke Lynk.id.  "web" = checkout sendiri (Midtrans) — aktifkan setelah env Vercel diisi.
  mode: "lynk",
  links: {
    gratis:    "https://lynk.id/aonecell",
    pemula:    "https://lynk.id/aonecell",
    siapkerja: "https://lynk.id/aonecell"
  },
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
