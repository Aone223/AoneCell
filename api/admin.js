// Admin: GET daftar pesanan, POST {id, action:"paid"|"reject"|"pending"}. Header: x-admin-key = ADMIN_PASSWORD
const crypto = require("crypto");
const { PAKET, readJson, siteUrl } = require("../lib/shop");
const { cmd, getJ, setJ } = require("../lib/db");

function ok(req) {
  const a = Buffer.from(String(req.headers["x-admin-key"] || ""));
  const b = Buffer.from(String(process.env.ADMIN_PASSWORD || ""));
  return b.length >= 8 && a.length === b.length && crypto.timingSafeEqual(a, b);
}

module.exports = async (req, res) => {
  res.setHeader("Cache-Control", "no-store");
  const pw = String(process.env.ADMIN_PASSWORD || "");
  if (!pw) return res.status(401).json({ error: "ADMIN_PASSWORD belum diisi di Vercel (lalu Redeploy)" });
  if (pw.length < 8) return res.status(401).json({ error: "ADMIN_PASSWORD di Vercel minimal 8 karakter. Ganti lalu Redeploy." });
  if (!ok(req)) return res.status(401).json({ error: "Password admin salah" });
  try {
    if (req.method === "POST") {
      const { id, action } = await readJson(req);
      const o = await getJ("ord:" + id);
      if (!o) return res.status(404).json({ error: "Pesanan tidak ditemukan" });
      if (!["paid", "reject", "pending"].includes(action)) return res.status(400).json({ error: "Aksi tidak dikenal" });
      o.status = action; o.updated = Date.now();
      await setJ("ord:" + id, o, "KEEPTTL");
      if (action !== "pending") await cmd("DEL", "amt:" + o.total);
      return res.json({ ok: true, order: o });
    }
    const ids = (await cmd("ZREVRANGE", "orders", 0, 99)) || [];
    const list = [];
    for (const id of ids) { const o = await getJ("ord:" + id); if (o) list.push({ ...o, paketNama: PAKET[o.paket].nama }); }
    res.json({ site: siteUrl(req), orders: list });
  } catch (e) {
    res.status(500).json({ error: e.message });
  }
};
