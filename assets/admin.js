// Dashboard admin AoneCell: konfirmasi pembayaran QRIS & kirim link via WhatsApp
(() => {
  const $ = s => document.querySelector(s);
  const rp = n => "Rp" + Number(n).toLocaleString("id-ID");
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  let K = ""; try { K = sessionStorage.getItem("aone_admin") || ""; } catch (_) {}
  let F = "pending", Q = "", DATA = null, seen = null;

  async function api(m, b) {
    const r = await fetch("/api/admin", { method: m, headers: { "x-admin-key": K, "Content-Type": "application/json" }, body: b ? JSON.stringify(b) : undefined });
    const j = await r.json();
    if (r.status === 401) { showLogin(j.error); throw new Error(j.error); }
    if (!r.ok) throw new Error(j.error); return j;
  }
  function showLogin(msg) { $("#app").hidden = true; $("#lg").hidden = false; if (msg && K) $("#le").textContent = msg; }
  function toast(msg) { const t = document.createElement("div"); t.className = "toast"; t.textContent = msg; document.body.appendChild(t);
    requestAnimationFrame(() => t.classList.add("in")); setTimeout(() => { t.classList.remove("in"); setTimeout(() => t.remove(), 300); }, 2600); }
  function ding() { try { const a = new (window.AudioContext || window.webkitAudioContext)(), o = a.createOscillator(), g = a.createGain();
    o.type = "sine"; o.frequency.setValueAtTime(880, a.currentTime); o.frequency.setValueAtTime(1320, a.currentTime + .12);
    g.gain.setValueAtTime(.25, a.currentTime); g.gain.exponentialRampToValueAtTime(.001, a.currentTime + .6); o.connect(g); g.connect(a.destination); o.start(); o.stop(a.currentTime + .6); } catch (_) {} }
  const waMsg = (o, site) => "https://wa.me/" + o.wa + "?text=" + encodeURIComponent(
    `Halo ${o.nama}, pembayaran ${rp(o.total)} untuk *${o.paketNama}* sudah kami terima. Terima kasih! 🙏\n\nDownload file di sini:\n${site}/pesanan.html?order_id=${o.id}\n\nSimpan kode pesanan *${o.id}* untuk download ulang kapan saja. Mulai dari file 00_MULAI_DI_SINI ya 😊\n\n— AoneCell`);
  const ago = t => { const s = (Date.now() - t) / 1000; return s < 60 ? "baru saja" : s < 3600 ? (s / 60 | 0) + " mnt lalu" : s < 86400 ? (s / 3600 | 0) + " jam lalu" : new Date(t).toLocaleDateString("id-ID"); };

  function stats() {
    const o = DATA.orders, today = new Date().toDateString();
    const pend = o.filter(x => x.status === "pending"), claim = pend.filter(x => x.claimed), paid = o.filter(x => x.status === "paid");
    const td = paid.filter(x => new Date(x.updated || x.t).toDateString() === today);
    $("#st").innerHTML = [
      ["Perlu dicek", claim.length, "mengaku sudah bayar", claim.length ? "hot" : ""],
      ["Menunggu bayar", pend.length - claim.length, "belum menekan tombol", ""],
      ["Lunas hari ini", td.length, rp(td.reduce((a, x) => a + x.total, 0)), ""],
      ["Total pendapatan", rp(paid.reduce((a, x) => a + x.total, 0)), paid.length + " pesanan lunas", ""],
    ].map(([a, b, c, h]) => `<div class="stat ${h}"><small>${a}</small><b>${b}</b><span>${c}</span></div>`).join("");
    document.title = (claim.length ? `(${claim.length}) ` : "") + "Admin · AoneCell";
    document.querySelectorAll("[data-f]").forEach(b => { b.classList.toggle("on", b.dataset.f === F); const n = { pending: pend.length, paid: paid.length, all: o.length }[b.dataset.f]; b.querySelector("em").textContent = n; });
  }
  function render() {
    if (!DATA) return; stats();
    const q = Q.toLowerCase().replace(/[^\w@.]/g, "");
    const L = DATA.orders.filter(o => (F === "all" || o.status === F) &&
      (!q || [o.nama, o.wa, o.email, o.id, String(o.total)].join(" ").toLowerCase().replace(/[^\w@. ]/g, "").includes(q)))
      .sort((a, b) => (+!!(b.status === "pending" && b.claimed)) - (+!!(a.status === "pending" && a.claimed)) || b.t - a.t);
    $("#ls").innerHTML = L.length ? L.map((o, i) => {
      const lab = { pending: o.claimed ? "Sudah bayar? Cek DANA" : "Belum bayar", paid: "Lunas", reject: "Ditolak" }[o.status];
      return `<div class="ocard ${o.status} ${o.claimed && o.status === "pending" ? "claim" : ""}" style="animation-delay:${Math.min(i, 10) * .04}s">
        <div class="amt"><small>Nominal</small><b>${rp(o.total)}</b><span class="pill ${o.status}${o.claimed && o.status === "pending" ? " claim" : ""}">${lab}</span></div>
        <div class="who"><b>${esc(o.nama)}</b><span>${esc(o.paketNama)}</span>
          <span><a href="https://wa.me/${esc(o.wa)}" target="_blank" rel="noopener">${esc(o.wa)}</a> · ${esc(o.email)}</span>
          <small class="mono">${esc(o.id)} · ${ago(o.t)}</small></div>
        <div class="acts">${o.status !== "paid"
          ? `<button class="btn btn-sm btn-g" data-a="paid" data-id="${o.id}">✔ Konfirmasi lunas</button>`
          : `<a class="btn btn-sm btn-y" target="_blank" rel="noopener" href="${waMsg(o, DATA.site)}">Kirim link via WA</a>`}
          ${o.status === "pending" ? `<button class="btn btn-sm btn-line" data-a="reject" data-id="${o.id}">Tolak</button>` : `<button class="btn btn-sm btn-line" data-a="pending" data-id="${o.id}">Batalkan</button>`}</div></div>`;
    }).join("") : `<div class="empty"><b>Tidak ada pesanan</b><span>${F === "pending" ? "Semua pesanan sudah diproses 🎉" : "Belum ada data"}</span></div>`;
    $("#ls").querySelectorAll("[data-a]").forEach(b => b.onclick = () => act(b.dataset.id, b.dataset.a));
  }
  function modal(o) {
    return new Promise(res => {
      const m = document.createElement("div"); m.className = "modal";
      m.innerHTML = `<div class="mbox"><h3>Konfirmasi pembayaran</h3><p>Pastikan di aplikasi DANA sudah masuk:</p>
        <div class="mamt">${rp(o.total)}</div><p style="color:var(--mut)">${esc(o.nama)} · ${esc(o.paketNama)}</p>
        <div class="mact"><button class="btn btn-line" data-r="0">Batal</button><button class="btn btn-g" data-r="1">✔ Ya, sudah masuk</button></div></div>`;
      document.body.appendChild(m); requestAnimationFrame(() => m.classList.add("in"));
      m.onclick = e => { const r = e.target.dataset.r; if (r !== undefined || e.target === m) { m.classList.remove("in"); setTimeout(() => m.remove(), 200); res(r === "1"); } };
    });
  }
  async function act(id, a) {
    const o = DATA.orders.find(x => x.id === id);
    if (a === "paid" && !(await modal(o))) return;
    if (a === "reject" && !confirm("Tolak pesanan " + rp(o.total) + "?")) return;
    try {
      await api("POST", { id, action: a }); await load(true);
      if (a === "paid") { toast("Lunas ✔ Membuka WhatsApp…"); const n = DATA.orders.find(x => x.id === id); if (n) window.open(waMsg(n, DATA.site), "_blank"); }
      else toast("Status diperbarui");
    } catch (e) { toast(e.message); }
  }
  async function load(quiet) {
    try {
      DATA = await api("GET"); $("#lg").hidden = true; $("#app").hidden = false;
      const claimed = new Set(DATA.orders.filter(o => o.status === "pending" && o.claimed).map(o => o.id));
      if (seen && [...claimed].some(id => !seen.has(id))) { ding(); toast("🔔 Ada pembeli yang sudah bayar!"); }
      seen = claimed; render();
      $("#upd").textContent = "Diperbarui " + new Date().toLocaleTimeString("id-ID", { hour: "2-digit", minute: "2-digit" });
    } catch (e) { if (!quiet && K) toast(e.message); }
  }
  $("#lg").onsubmit = e => { e.preventDefault(); K = $("#pw").value; try { sessionStorage.setItem("aone_admin", K); } catch (_) {} load(); };
  $("#out").onclick = () => { try { sessionStorage.removeItem("aone_admin"); } catch (_) {} K = ""; location.reload(); };
  document.querySelectorAll("[data-f]").forEach(b => b.onclick = () => { F = b.dataset.f; render(); });
  $("#q").oninput = e => { Q = e.target.value; render(); };
  $("#rf").onclick = () => load();
  if (K) load(); else showLogin();
  setInterval(() => { if (K && document.visibilityState === "visible") load(true); }, 15000);
})();
