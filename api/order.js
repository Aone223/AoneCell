// GET /api/order?id=AC-XX-...  -> status pembayaran + link download jika lunas
const { PAKET, CORE, auth, links, paketFromOrder } = require("../lib/shop");
const PAID = ["settlement", "capture"];

module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  const id = String((req.query && req.query.id) || "").trim().toUpperCase();
  const key = paketFromOrder(id);
  if (!key) return res.status(400).json({ error: "Kode pesanan tidak valid" });
  const p = PAKET[key];
  if (p.harga === 0) return res.json({ paid: true, paket: p.nama, links: links(key) });
  try {
    const r = await fetch(`${CORE}/${encodeURIComponent(id)}/status`, { headers: { Accept: "application/json", Authorization: auth() } });
    const j = await r.json();
    if (j.status_code === "404") return res.status(404).json({ error: "Pesanan tidak ditemukan" });
    const st = j.transaction_status;
    const paid = PAID.includes(st) && (st !== "capture" || j.fraud_status === "accept");
    if (!paid) return res.json({ paid: false, status: st || "unknown", paket: p.nama });
    if (String(j.gross_amount).split(".")[0] !== String(p.harga)) return res.status(409).json({ error: "Nominal tidak sesuai, hubungi kami" });
    res.json({ paid: true, paket: p.nama, links: links(key) });
  } catch (e) {
    res.status(500).json({ error: e.message });
  }
};
