Beat: web
Angle: Web is the only lane whose material is about the reader's site, which is exactly what the prompt asks for.

## Safari wants H.264 video and range requests
Safari plays H.264/AAC MP4 or HLS and simply refuses WebM, which is why a file that works in Chrome shows up black in Safari. The [fix lives server-side too](https://copyprogramming.com/howto/html-video-tag-not-working-in-safari): it has to send Accept-Ranges: bytes and answer range requests with 206 partial content.
- https://copyprogramming.com/howto/html-video-tag-not-working-in-safari (undated)
