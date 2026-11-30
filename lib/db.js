// Upstash Redis (REST). Isi env dari integrasi Upstash/Vercel KV:
// KV_REST_API_URL + KV_REST_API_TOKEN  (atau UPSTASH_REDIS_REST_URL + UPSTASH_REDIS_REST_TOKEN)
const URL_ = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
const TOK = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;

async function cmd(...args) {
  if (!URL_ || !TOK) throw new Error("Database belum disambungkan (Upstash) di Vercel");
  const r = await fetch(URL_, { method: "POST", headers: { Authorization: "Bearer " + TOK, "Content-Type": "application/json" }, body: JSON.stringify(args) });
  const j = await r.json();
  if (j.error) throw new Error("DB: " + j.error);
  return j.result;
}
const getJ = async k => { const v = await cmd("GET", k); return v ? JSON.parse(v) : null; };
const setJ = (k, v, ...opt) => cmd("SET", k, JSON.stringify(v), ...opt);
module.exports = { cmd, getJ, setJ };
