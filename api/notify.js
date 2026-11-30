// Webhook notifikasi Midtrans (Payment Notification URL). Memverifikasi tanda tangan lalu mencatat ke log.
const crypto = require("crypto");
const { readJson } = require("../lib/shop");

module.exports = async (req, res) => {
  if (req.method !== "POST") return res.status(200).send("ok");
  try {
    const n = await readJson(req);
    const sig = crypto.createHash("sha512").update(n.order_id + n.status_code + n.gross_amount + (process.env.MIDTRANS_SERVER_KEY || "")).digest("hex");
    if (sig !== n.signature_key) return res.status(403).send("invalid signature");
    console.log("MIDTRANS", n.order_id, n.transaction_status, n.payment_type, n.gross_amount);
    res.status(200).send("ok");
  } catch (e) {
    res.status(400).send("bad request");
  }
};
