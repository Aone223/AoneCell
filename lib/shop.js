// Data paket & helper Midtrans. Harga HANYA ditentukan di server (tidak bisa diubah pembeli).
const PAKET = {
  gratis:    { kode: "GR", nama: "AoneCell Gratis · Level 1–2",            harga: 0,      env: "LINKS_GRATIS" },
  pemula:    { kode: "PM", nama: "AoneCell Pemula · Level 1–7",            harga: 49000,  env: "LINKS_PEMULA" },
  siapkerja: { kode: "SK", nama: "AoneCell Siap Kerja Admin · Level 1–27", harga: 149000, env: "LINKS_SIAPKERJA" },
};
const BY_KODE = Object.fromEntries(Object.entries(PAKET).map(([k, v]) => [v.kode, k]));

const PROD = process.env.MIDTRANS_PRODUCTION === "true";
const SNAP = PROD ? "https://app.midtrans.com/snap/v1/transactions" : "https://app.sandbox.midtrans.com/snap/v1/transactions";
const CORE = PROD ? "https://api.midtrans.com/v2" : "https://api.sandbox.midtrans.com/v2";

function auth() {
  const k = process.env.MIDTRANS_SERVER_KEY;
  if (!k) throw new Error("MIDTRANS_SERVER_KEY belum diisi di Vercel");
  return "Basic " + Buffer.from(k + ":").toString("base64");
}

// LINKS_* format:  Judul|https://link ;; Judul 2|https://link2
function links(paketKey) {
  const raw = process.env[PAKET[paketKey].env] || "";
  return raw.split(";;").map(s => s.trim()).filter(Boolean).map(s => {
    const i = s.indexOf("|");
    return i < 0 ? { label: "Download", url: s } : { label: s.slice(0, i).trim(), url: s.slice(i + 1).trim() };
  });
}

function paketFromOrder(id) {
  const m = /^AC-([A-Z]{2})-/.exec(id || "");
  return m ? BY_KODE[m[1]] : null;
}

function siteUrl(req) {
  if (process.env.SITE_URL) return process.env.SITE_URL.replace(/\/$/, "");
  const host = req.headers["x-forwarded-host"] || req.headers.host;
  return "https://" + host;
}

async function readJson(req) {
  if (req.body && typeof req.body === "object") return req.body;
  if (typeof req.body === "string") return JSON.parse(req.body || "{}");
  let d = ""; for await (const c of req) d += c; return JSON.parse(d || "{}");
}

module.exports = { PAKET, PROD, SNAP, CORE, auth, links, paketFromOrder, siteUrl, readJson };
