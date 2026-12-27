// Sends uvod.mp4 in parts (HTTP Range, answer 206). Cloudflare Pages can't do it for static files and seeking in the video then doesn't work in Chrome
// (it jumps back to the start). Other files don't go through here (_routes.json).
// The free plan gives a worker 10 ms of CPU per request and every byte that flows through its code or through pipeTo costs some of it. Over the limit
// Cloudflare cuts the answer and the video freezes a few seconds after the start (27 Dec 2026). So no long stream goes through here:
// - from the start to the end: the body of the static file is handed over as it is, which costs nothing;
// - anything else (a seek): at most the rest of one piece of PIECE bytes (video/0.bin, 1.bin, … made by build.py). A shorter 206 than asked for is allowed,
//   Content-Range says what was sent and the browser asks for the next part itself.
// build.py fills in the values below.
const LENGTH = 0/*VIDEO_LENGTH*/;
const PIECE = 0/*PIECE_LENGTH*/;
const ETAG = '"0/*VIDEO_HASH*/"';

export default {
  async fetch(request, env) {
    const range = /^bytes=(\d*)-(\d*)$/.exec((request.headers.get("Range") || "").trim());
    const condition = request.headers.get("If-Range");
    const whole = !range || (range[1] === "" && range[2] === "") || (condition && condition !== ETAG);
    if (!LENGTH || (request.method !== "GET" && request.method !== "HEAD")) return env.ASSETS.fetch(request);

    const h = new Headers({ "Content-Type": "video/mp4", "Accept-Ranges": "bytes", "ETag": ETAG, "Cache-Control": "public, max-age=0, must-revalidate", "X-Robots-Tag": "noindex, nofollow" });
    const head = request.method === "HEAD";
    if (whole) {
      if (request.headers.get("If-None-Match") === ETAG) return new Response(null, { status: 304, headers: h });
      return new Response(head ? null : await body(env, request.url), { status: 200, headers: h });
    }

    const from = range[1] === "" ? Math.max(0, LENGTH - Number(range[2])) : Number(range[1]);
    let to = range[1] === "" || range[2] === "" ? LENGTH - 1 : Math.min(Number(range[2]), LENGTH - 1);
    if (from >= LENGTH || from > to) return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${LENGTH}` } });

    const all = from === 0 && to === LENGTH - 1, i = Math.floor(from / PIECE), end = Math.min((i + 1) * PIECE, LENGTH) - 1;
    if (!all) to = Math.min(to, end);
    h.set("Content-Range", `bytes ${from}-${to}/${LENGTH}`);
    if (head) return new Response(null, { status: 206, headers: h });
    if (all) return new Response(await body(env, request.url), { status: 206, headers: h });
    const piece = await body(env, new URL(`/video/${i}.bin`, request.url));
    if (from === i * PIECE && to === end) return new Response(piece, { status: 206, headers: h });
    return new Response(new Uint8Array(await new Response(piece).arrayBuffer(), from - i * PIECE, to - from + 1), { status: 206, headers: h });
  },
};

async function body(env, url) {
  const file = await env.ASSETS.fetch(new Request(url));
  if (file.status !== 200) throw new Error(`${url}: ${file.status}`);
  return file.body;
}
