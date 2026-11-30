// POST /api/checkout  {paket, nama, email, wa}  -> {redirect_url, order_id}
const crypto = require("crypto");
const { PAKET, SNAP, auth, siteUrl, readJson } = require("../lib/shop");

module.exports = async (req, res) => {
  if (req.method !== "POST") return res.status(405).json({ error: "Metode tidak diizinkan" });
  try {
    const b = await readJson(req);
    const key = String(b.paket || "");
    const p = PAKET[key];
    const nama = String(b.nama || "").trim().slice(0, 60);
    const email = String(b.email || "").trim().slice(0, 100);
    const wa = String(b.wa || "").replace(/[^\d+]/g, "").slice(0, 20);
    if (!p) return res.status(400).json({ error: "Paket tidak dikenal" });
    if (nama.length < 2) return res.status(400).json({ error: "Nama wajib diisi" });
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return res.status(400).json({ error: "Email tidak valid" });

    if (p.harga === 0) return res.json({ free: true, order_id: "AC-GR-GRATIS" });

    const order_id = `AC-${p.kode}-${Date.now().toString(36)}-${crypto.randomBytes(3).toString("hex")}`.toUpperCase();
    const site = siteUrl(req);
    const r = await fetch(SNAP, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json", Authorization: auth() },
      body: JSON.stringify({
        transaction_details: { order_id, gross_amount: p.harga },
        item_details: [{ id: key, price: p.harga, quantity: 1, name: p.nama.slice(0, 50) }],
        customer_details: { first_name: nama, email, phone: wa },
        callbacks: { finish: `${site}/pesanan.html?order_id=${order_id}` },
        expiry: { unit: "hours", duration: 24 },
      }),
    });
    const j = await r.json();
    if (!r.ok || !j.redirect_url) return res.status(502).json({ error: "Gagal membuat pembayaran", detail: j.error_messages || j });
    res.json({ order_id, redirect_url: j.redirect_url });
  } catch (e) {
    res.status(500).json({ error: e.message });
  }
};
