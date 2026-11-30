// GET /api/dana-status?id=AD-..  -> status pesanan DANA, link download kalau sudah dikonfirmasi
const { PAKET, links } = require("../lib/shop");
const { getJ, setJ } = require("../lib/db");

module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  const id = String((req.query && req.query.id) || "").trim().toUpperCase();
  if (!/^AD-[A-Z]{2}-[0-9A-F]{10}$/.test(id)) return res.status(400).json({ error: "Kode pesanan tidak valid" });
  try {
    const o = await getJ("ord:" + id);
    if (!o) return res.status(404).json({ error: "Pesanan tidak ditemukan" });
    const p = PAKET[o.paket];
    // pembeli menekan "Saya sudah bayar"
    if (req.method === "POST" && o.status === "pending" && !o.claimed) { o.claimed = Date.now(); await setJ("ord:" + id, o, "KEEPTTL"); }
    const base = { id, paket: p.nama, total: o.total, status: o.status, claimed: !!o.claimed, t: o.t };
    if (o.status !== "paid") return res.json({ ...base, paid: false });
    res.json({ ...base, paid: true, links: links(o.paket) });
  } catch (e) {
    res.status(500).json({ error: e.message });
  }
};
