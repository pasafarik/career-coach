// Sends uvod.mp4 in parts (HTTP Range, answer 206). Cloudflare Pages can't do it for static files and seeking in the video then doesn't work in Chrome
// (it jumps back to the start). Other files don't go through here (_routes.json).
// build.py fills in the length: the file from ASSETS has no Content-Length header (verified 24 Dec 2026).
const LENGTH = 0/*VIDEO_LENGTH*/;

export default {
  async fetch(request, env) {
    if (request.method !== "GET" && request.method !== "HEAD") return env.ASSETS.fetch(request);
    const file = await env.ASSETS.fetch(new Request(request.url));
    if (file.status !== 200 || !file.body) return file;

    const length = LENGTH;
    const h = new Headers(file.headers);
    h.set("Accept-Ranges", "bytes");
    h.set("Content-Type", "video/mp4");
    h.set("X-Robots-Tag", "noindex, nofollow");
    h.delete("Content-Encoding");
    if (!length) return new Response(file.body, { status: 200, headers: h });

    const m = /^bytes=(\d*)-(\d*)$/.exec((request.headers.get("Range") || "").trim());
    const condition = request.headers.get("If-Range");
    const whole = !m || (m[1] === "" && m[2] === "") || (condition && condition !== h.get("ETag"));
    if (whole) {
      if (request.method === "HEAD") { await file.body.cancel(); return new Response(null, { status: 200, headers: h }); }
      return new Response(file.body, { status: 200, headers: h });
    }

    let from, to;
    if (m[1] === "") { from = Math.max(0, length - Number(m[2])); to = length - 1; }
    else { from = Number(m[1]); to = m[2] === "" ? length - 1 : Math.min(Number(m[2]), length - 1); }
    if (from >= length || from > to) {
      await file.body.cancel();
      return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${length}` } });
    }
    h.set("Content-Range", `bytes ${from}-${to}/${length}`);
    h.set("Content-Length", String(to - from + 1));
    if (request.method === "HEAD") { await file.body.cancel(); return new Response(null, { status: 206, headers: h }); }

    const { readable, writable } = new FixedLengthStream(to - from + 1);
    cut(file.body, writable, from, to).catch(() => {});
    return new Response(readable, { status: 206, headers: h });
  },
};

async function cut(body, target, from, to) {
  const read = body.getReader(), write = target.getWriter();
  let position = 0;
  try {
    while (position <= to) {
      const { done, value } = await read.read();
      if (done) break;
      const start = Math.max(0, from - position), end = Math.min(value.byteLength, to + 1 - position);
      if (end > start) await write.write(value.subarray(start, end));
      position += value.byteLength;
    }
    await write.close();
  } catch (e) {
    await write.abort(e).catch(() => {});
  } finally {
    await read.cancel().catch(() => {});
  }
}
