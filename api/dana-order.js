// POST /api/dana-order {paket,nama,email,wa} -> buat pesanan dengan nominal unik untuk dibayar via QRIS DANA
const crypto = require("crypto");
const { PAKET, readJson } = require("../lib/shop");
const { cmd, setJ } = require("../lib/db");
const DAY = 60 * 60 * 24;

module.exports = async (req, res) => {
  if (req.method !== "POST") return res.status(405).json({ error: "Metode tidak diizinkan" });
  try {
    const b = await readJson(req);
    const key = String(b.paket || ""), p = PAKET[key];
    const nama = String(b.nama || "").trim().slice(0, 60);
    const email = String(b.email || "").trim().slice(0, 100);
    const wa = String(b.wa || "").replace(/[^\d]/g, "").replace(/^0/, "62").slice(0, 16);
    if (!p) return res.status(400).json({ error: "Paket tidak dikenal" });
    if (nama.length < 2) return res.status(400).json({ error: "Nama wajib diisi" });
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return res.status(400).json({ error: "Email tidak valid" });
    if (wa.length < 9) return res.status(400).json({ error: "Nomor WhatsApp wajib diisi (untuk kirim file)" });
    if (p.harga === 0) return res.json({ free: true, order_id: "AC-GR-GRATIS" });

    // nominal unik: harga + 1..499, dikunci 24 jam supaya tidak bentrok dengan pesanan lain
    let total = 0;
    for (let i = 0; i < 30 && !total; i++) {
      const t = p.harga + 1 + crypto.randomInt(499);
      if (await cmd("SET", "amt:" + t, "1", "NX", "EX", DAY)) total = t;
    }
    if (!total) return res.status(503).json({ error: "Sedang ramai, coba lagi sebentar" });

    const id = `AD-${p.kode}-${crypto.randomBytes(5).toString("hex")}`.toUpperCase();
    const o = { id, paket: key, nama, email, wa, total, status: "pending", t: Date.now() };
    await setJ("ord:" + id, o, "EX", DAY * 365);
    await cmd("ZADD", "orders", o.t, id);
    res.json({ order_id: id, total });
  } catch (e) {
    res.status(500).json({ error: e.message });
  }
};
