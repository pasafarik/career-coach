// Posílá uvod.mp4 po částech (HTTP Range, odpověď 206). Cloudflare Pages to u statických souborů neumí a v Chromu
// pak ve videu nejde přeskakovat (vrací se na začátek). Ostatní soubory jdou mimo (_routes.json).
// Délku doplní build.py: soubor z ASSETS hlavičku Content-Length nemá (ověřeno 24. 12. 2026).
const DELKA = 0/*DELKA_VIDEA*/;

export default {
  async fetch(request, env) {
    if (request.method !== "GET" && request.method !== "HEAD") return env.ASSETS.fetch(request);
    const soubor = await env.ASSETS.fetch(new Request(request.url));
    if (soubor.status !== 200 || !soubor.body) return soubor;

    const delka = DELKA;
    const h = new Headers(soubor.headers);
    h.set("Accept-Ranges", "bytes");
    h.set("Content-Type", "video/mp4");
    h.set("X-Robots-Tag", "noindex, nofollow");
    h.delete("Content-Encoding");
    if (!delka) return new Response(soubor.body, { status: 200, headers: h });

    const m = /^bytes=(\d*)-(\d*)$/.exec((request.headers.get("Range") || "").trim());
    const podminka = request.headers.get("If-Range");
    const cele = !m || (m[1] === "" && m[2] === "") || (podminka && podminka !== h.get("ETag"));
    if (cele) {
      if (request.method === "HEAD") { await soubor.body.cancel(); return new Response(null, { status: 200, headers: h }); }
      return new Response(soubor.body, { status: 200, headers: h });
    }

    let od, po;
    if (m[1] === "") { od = Math.max(0, delka - Number(m[2])); po = delka - 1; }
    else { od = Number(m[1]); po = m[2] === "" ? delka - 1 : Math.min(Number(m[2]), delka - 1); }
    if (od >= delka || od > po) {
      await soubor.body.cancel();
      return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${delka}` } });
    }
    h.set("Content-Range", `bytes ${od}-${po}/${delka}`);
    h.set("Content-Length", String(po - od + 1));
    if (request.method === "HEAD") { await soubor.body.cancel(); return new Response(null, { status: 206, headers: h }); }

    const { readable, writable } = new FixedLengthStream(po - od + 1);
    vystrihni(soubor.body, writable, od, po).catch(() => {});
    return new Response(readable, { status: 206, headers: h });
  },
};

async function vystrihni(telo, cil, od, po) {
  const cti = telo.getReader(), pis = cil.getWriter();
  let pozice = 0;
  try {
    while (pozice <= po) {
      const { done, value } = await cti.read();
      if (done) break;
      const zac = Math.max(0, od - pozice), kon = Math.min(value.byteLength, po + 1 - pozice);
      if (kon > zac) await pis.write(value.subarray(zac, kon));
      pozice += value.byteLength;
    }
    await pis.close();
  } catch (e) {
    await pis.abort(e).catch(() => {});
  } finally {
    await cti.cancel().catch(() => {});
  }
}
