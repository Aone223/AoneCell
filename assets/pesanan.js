// Halaman pesanan pembeli: bayar QRIS -> tunggu konfirmasi -> download
(() => {
  const $ = s => document.querySelector(s);
  const out = $("#out"), oid = $("#oid");
  const rp = n => "Rp" + Number(n).toLocaleString("id-ID");
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  let timer, tick, tries = 0, lastState = "";

  function toast(msg) {
    const t = document.createElement("div"); t.className = "toast"; t.textContent = msg;
    document.body.appendChild(t); requestAnimationFrame(() => t.classList.add("in"));
    setTimeout(() => { t.classList.remove("in"); setTimeout(() => t.remove(), 300); }, 2400);
  }
  function confetti() {
    const c = document.createElement("canvas"); c.className = "confetti"; document.body.appendChild(c);
    const x = c.getContext("2d"), W = c.width = innerWidth, H = c.height = innerHeight;
    const col = ["#FACC15", "#16A34A", "#22C55E", "#3B82F6", "#F97316", "#fff"];
    const P = Array.from({ length: 160 }, () => ({ x: W / 2, y: H * .35, vx: (Math.random() - .5) * 16, vy: -Math.random() * 16 - 4, s: 6 + Math.random() * 6, r: Math.random() * 6, vr: (Math.random() - .5) * .3, c: col[Math.random() * col.length | 0] }));
    let f = 0; (function draw() {
      x.clearRect(0, 0, W, H);
      P.forEach(p => { p.x += p.vx; p.y += p.vy; p.vy += .45; p.vx *= .99; p.r += p.vr; x.save(); x.translate(p.x, p.y); x.rotate(p.r); x.fillStyle = p.c; x.fillRect(-p.s / 2, -p.s / 4, p.s, p.s / 2); x.restore(); });
      if (f++ < 200) requestAnimationFrame(draw); else c.remove();
    })();
  }
  const steps = n => `<div class="prog">${["Pesan", "Bayar", "Konfirmasi", "Download"].map((t, i) =>
    `<div class="${i < n ? "done" : i === n ? "now" : ""}"><span>${i < n ? "✓" : i + 1}</span><small>${t}</small></div>`).join("<i></i>")}</div>`;
  const hasWA = () => /\d{9,}/.test(((window.AONE && AONE.kontak.wa) || "").replace(/\D/g, ""));
  const waAdmin = j => "https://wa.me/" + ((window.AONE && AONE.kontak.wa) || "").replace(/\D/g, "") + "?text=" +
    encodeURIComponent(`Halo AoneCell, saya sudah bayar pesanan ${j.id} sebesar ${rp(j.total)}. Berikut bukti pembayarannya:`);

  function vDownload(j, id) {
    const L = (j.links || []).map((l, i) => `<a class="dl" style="animation-delay:${.15 + i * .08}s" href="${esc(l.url)}" target="_blank" rel="noopener">
      <span class="dli">⬇</span><span><b>${esc(l.label)}</b><small>Buka & unduh</small></span><span class="arr">→</span></a>`).join("") || "<p>Link sedang disiapkan. Hubungi kami.</p>";
    return `${steps(4)}<div class="card ok-card"><div class="okmark"><svg viewBox="0 0 52 52"><circle cx="26" cy="26" r="24"/><path d="M15 27l7 7 15-16"/></svg></div>
      <h2 style="text-align:center;margin-top:10px">Pembayaran diterima!</h2>
      <p style="text-align:center;color:var(--mut)">${esc(j.paket)}</p>
      <div class="codebox"><small>Kode pesanan</small><b class="mono">${esc(id)}</b><button class="btn btn-sm btn-line" data-copy="${esc(id)}">Salin</button></div>
      <div class="dls">${L}</div>
      <p class="hint">Mulai dari file <b>00_MULAI_DI_SINI</b>. Simpan kode pesanan untuk download ulang kapan saja.</p></div>`;
  }
  function vPay(j) {
    if (j.status === "reject") return `${steps(2)}<div class="card"><span class="eyebrow" style="color:#C2410C">Pembayaran belum ditemukan</span>
      <h3 style="margin:10px 0">${esc(j.paket)}</h3><p>Kami belum menemukan pembayaran <b>${rp(j.total)}</b>. Kalau kamu sudah membayar, kirim bukti transfer ke kami.</p>
      ${hasWA() ? `<a class="btn btn-g" href="${waAdmin(j)}" target="_blank" rel="noopener" style="margin-top:14px">Kirim bukti via WhatsApp</a>` : `<a class="btn btn-g" href="kontak.html" style="margin-top:14px">Hubungi kami</a>`}</div>`;
    if (j.claimed) return `${steps(2)}<div class="card wait-card"><div class="pulse"><span></span><span></span><b>⏳</b></div>
      <h2 style="text-align:center">Menunggu konfirmasi</h2>
      <p style="text-align:center;color:var(--mut);max-width:460px;margin:8px auto 0">Pembayaran <b>${rp(j.total)}</b> sedang kami cek. Halaman ini <b>berubah otomatis</b> begitu dikonfirmasi, dan link juga dikirim ke WhatsApp-mu.</p>
      <div class="codebox"><small>Kode pesanan</small><b class="mono">${esc(j.id)}</b><button class="btn btn-sm btn-line" data-copy="${esc(j.id)}">Salin</button></div>
      ${hasWA() ? `<a class="btn btn-line" href="${waAdmin(j)}" target="_blank" rel="noopener" style="width:100%">Kirim bukti bayar via WhatsApp (opsional)</a>` : ""}</div>`;
    return `${steps(1)}<div class="paygrid">
      <div class="card qcard"><div class="qhead"><span>QRIS</span><small>${esc(j.merchant || "")}</small></div>
        <div class="qwrap">${j.qr || ""}<i class="scan"></i></div>
        <div class="qamt"><small>Total bayar</small><b>${rp(j.total)}</b></div>
        <div class="timer" id="tmr"></div></div>
      <div class="card"><span class="eyebrow">Cara bayar</span>
        <ol class="howpay2"><li><span><b>Buka aplikasi</b> yang mendukung QRIS: DANA, GoPay, OVO, ShopeePay, atau m-banking.</span></li>
        <li><span><b>Scan QR</b> di samping. Di HP? Screenshot dulu, lalu pilih <i>upload dari galeri</i> di aplikasimu.</span></li>
        <li><span><b>Nominal sudah terisi otomatis</b> ${rp(j.total)}. Pastikan sama persis, lalu bayar.</span></li>
        <li><span>Tekan tombol di bawah setelah berhasil.</span></li></ol>
        <p class="warn">Nama penerima tertulis <b>${esc(j.merchant || "")}</b>. Itu benar, QRIS resmi AoneCell.</p>
        <button class="btn btn-y" id="paid" style="width:100%;margin-top:14px">✔ Saya sudah bayar</button>
        <details class="alt"><summary>QR tidak bisa discan?</summary><p>Pakai QRIS statis di bawah, lalu <b>ketik nominal persis ${rp(j.total)}</b>.</p><img src="assets/qris-dana.jpg" alt="QRIS statis" loading="lazy"></details>
        <p style="font-size:13px;color:var(--mut);margin-top:12px">Kode pesanan: <b class="mono">${esc(j.id)}</b></p></div></div>`;
  }
  function countdown(exp) {
    clearInterval(tick); const el = $("#tmr"); if (!el || !exp) return;
    const f = () => { const s = Math.max(0, Math.floor((exp - Date.now()) / 1000)); const h = String(s / 3600 | 0).padStart(2, "0"), m = String(s / 60 % 60 | 0).padStart(2, "0"), x = String(s % 60).padStart(2, "0");
      el.innerHTML = s ? `Bayar sebelum <b class="mono">${h}:${m}:${x}</b>` : "Waktu pembayaran habis"; };
    f(); tick = setInterval(f, 1000);
  }
  function bind(j, id) {
    out.querySelectorAll("[data-copy]").forEach(b => b.onclick = () => { navigator.clipboard && navigator.clipboard.writeText(b.dataset.copy); toast("Kode pesanan disalin"); });
    const p = $("#paid"); if (p) p.onclick = () => { p.disabled = true; p.textContent = "Mengirim…"; cek(id, true); };
    countdown(j.expires);
  }
  function render(html, state) {
    if (state === lastState && state !== "pay") return;
    out.classList.remove("swap"); void out.offsetWidth; out.innerHTML = html; out.classList.add("swap"); lastState = state;
  }

  async function cek(id, post) {
    clearTimeout(timer);
    if (!out.innerHTML) out.innerHTML = `<div class="card skel"><i></i><i></i><i></i></div>`;
    try {
      const d = id.toUpperCase().startsWith("AD-");
      const r = await fetch((d ? "/api/dana-status?id=" : "/api/order?id=") + encodeURIComponent(id), { method: post ? "POST" : "GET" });
      const j = await r.json(); if (!r.ok) throw new Error(j.error || "Gagal");
      try { localStorage.setItem("aone_last_order", id); } catch (_) {}
      if (j.paid) { const first = lastState && lastState !== "paid"; render(vDownload(j, id), "paid"); bind(j, id); if (first) confetti(); if (first) toast("Pembayaran dikonfirmasi 🎉"); return; }
      const st = j.claimed ? "wait" : j.status === "reject" ? "reject" : "pay";
      if (st !== lastState) { render(vPay(j), st); bind(j, id); if (post) toast("Terima kasih! Kami cek pembayaranmu"); }
      if (j.status === "pending" && tries++ < 720) timer = setTimeout(() => cek(id), j.claimed ? 6000 : 15000);
    } catch (x) {
      out.innerHTML = `<div class="card"><b>${esc(x.message)}</b><p>Periksa kembali kode pesananmu, atau <a href="kontak.html">hubungi kami</a>.</p></div>`;
    }
  }
  $("#cf").onsubmit = e => { e.preventDefault(); const v = oid.value.trim(); if (v) { tries = 0; lastState = ""; out.innerHTML = ""; cek(v); } };
  let q = new URLSearchParams(location.search).get("order_id");
  if (!q) { try { q = localStorage.getItem("aone_last_order"); } catch (_) {} }
  if (q) { oid.value = q; cek(q); }
})();
