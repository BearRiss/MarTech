# 🎞️ Kỹ năng — Video HyperFrames (tạo video từ HTML/code)

> **Tra cứu khi:** cần tạo video từ HTML/CSS/animation/code → MP4. Nhóm đầy đủ 19 skill HyperFrames (HeyGen).
> **Bắt đầu luôn ở skill `hyperframes` (router)** — nó tự định tuyến tới workflow phù hợp.

## Router (đọc trước)
- **hyperframes** — Điểm vào bắt buộc, capability map + intent router cho mọi yêu cầu video.

## Core (vận hành)
- **hyperframes-cli** — CLI dev loop: init/add/catalog/capture/lint/preview/render/publish/cloud.
- **hyperframes-core** — Composition contract: cấu trúc project, `data-*` timing, tracks, deterministic render.
- **hyperframes-animation** — Toàn bộ kiến thức animation + 7 runtime adapter (GSAP, Lottie, Three.js, Anime.js, CSS, WAAPI, TypeGPU).
- **hyperframes-creative** — Định hướng sáng tạo: design spec, palette, typography, narration, audio-reactive.
- **hyperframes-keyframes** — Keyframe seek-safe 2D/3D, GSAP/WAAPI timelines, SVG morph/draw.
- **hyperframes-registry** — Cài/khám phá/wire registry blocks & components.
- **media-use** — Agent Media OS: resolve BGM/SFX/image/icon/voice/LUT; TTS/music/image generate; transcription.

## Workflows tạo video (chuyên dụng)
- **general-video** — Composition tự do khi không có workflow chuyên dụng.
- **motion-graphics** — Motion graphic ngắn, motion là thông điệp.
- **faceless-explainer** — Text/bài viết → video giải thích (typography, diagram, data-viz).
- **slideshow** — Slideshow/pitch deck tương tác có presenter mode.
- **embedded-captions** — Thêm phụ đề/caption cho video talking-head có sẵn.
- **music-to-video** — Bài hát → video beat-synced (lyric, slideshow, kinetic promo).
- **product-launch-video** — URL product/marketing → video quảng bá/spo sản phẩm.
- **pr-to-video** — GitHub PR → video giải thích thay đổi code.
- **talking-head-recut** — Dựng lại (recut) video người nói chuyện từ footage.

## Port / nhập từ ngoài
- **figma** — Nhập Figma content (assets, brand tokens, storyboard) → composition.
- **remotion-to-hyperframes** — Port Remotion (React) source sang HyperFrames HTML.

> **Yêu cầu chạy:** Node ≥22 ✓ (v24.19) · FFmpeg ✓ (9.0) · CLI `npx hyperframes` ✓ (v0.7.107).
> **Miễn phí khi render local** (`--on-device`); cloud HeyGen mới tính phí.
