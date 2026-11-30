// Ubah QRIS statis menjadi QRIS dinamis berisi nominal (pembeli tidak perlu mengetik angka).
const QRCode = require("qrcode");
const STATIC = process.env.QRIS_STATIC ||
  "00020101021126570011ID.DANA.WWW011893600915303273460902090327346090303UMI51440014ID.CO.QRIS.WWW0215ID10265355972190303UMI5204481453033605802ID5911FTI PROJECT6013Kab. Tabalong61057151563048D9E";

function crc16(s) {
  let c = 0xffff;
  for (const ch of Buffer.from(s, "utf8")) {
    c ^= ch << 8;
    for (let i = 0; i < 8; i++) c = (c & 0x8000 ? (c << 1) ^ 0x1021 : c << 1) & 0xffff;
  }
  return c.toString(16).toUpperCase().padStart(4, "0");
}
function dynamicPayload(amount) {
  let b = STATIC.slice(0, -8).replace("010211", "010212");
  const a = String(Math.round(amount));
  const tag = "54" + String(a.length).padStart(2, "0") + a;
  const i = b.indexOf("5802ID");
  b = b.slice(0, i) + tag + b.slice(i) + "6304";
  return b + crc16(b);
}
async function qrSvg(amount) {
  return QRCode.toString(dynamicPayload(amount), { type: "svg", errorCorrectionLevel: "M", margin: 1, color: { dark: "#0C1611", light: "#FFFFFF" } });
}
const merchant = () => { const m = /5802ID59(\d{2})/.exec(STATIC); return m ? STATIC.substr(m.index + 10, +m[1]) : ""; };
module.exports = { crc16, dynamicPayload, qrSvg, merchant, STATIC };
