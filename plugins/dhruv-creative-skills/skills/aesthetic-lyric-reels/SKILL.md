---
name: aesthetic-lyric-reels
description: Create original cute hand-drawn, pastel crayon-style animated song and romantic lyric reels from user-provided audio, video or timed lyrics. Use for aesthetic doodle reels, music-synced cartoon clips, and Remotion lyric animations; not for static posters or unrelated video editing.
---
# Aesthetic Lyric Reels
Deliver a finished video, not merely a storyboard or a slideshow. Prefer Remotion, original SVG characters and FFmpeg for a low-cost local workflow. Read `references/style.md` for the visual grammar and `references/workflow.md` for implementation and review.

## 1. Establish inputs
- Inspect the actual supplied media with ffprobe and sample frames; do not assume its orientation, duration, song or lyrics. Extract audio locally for timing if present and permitted. Never send private media to paid external services without permission.
- Default to 1080x1920, 30 fps, H.264 MP4, muted, with the same duration as the chosen excerpt. Preserve reference aspect ratio only when requested. Do not stretch art.
- Use user-supplied lyrics or transcribe authorized supplied media if transcription is available. Never invent missing words or retrieve full copyrighted lyrics. If lyrics cannot be verified, use original short mood captions or render a text-free version and disclose it. Do not include song audio unless explicitly requested and authorized.
- Create a timeline JSON with duration, fps, canvas dimensions and contiguous scenes; include start/end seconds, text, emotion, action, palette and transition. Align lyric events to audible words, pauses and beats; do not confuse a beat onset with a lyric onset. Use the included validator.

## 2. Art direction and story
- Make a distinct original character set, with consistent silhouettes, eye shapes, accessories and proportions. Build reusable layered SVG or rigged assets (body, eyes, mouth, arms, props); do not trace branded characters or reuse reference watermarks.
- Translate every lyric phrase into a visual action and emotional change. Use specific gestures, reaction shots and playful typography rather than generic romantic imagery.
- Keep the palette cohesive, with textured cream/pastel fields, deep blue or dark ink, pink accents and hand-drawn decorative marks. Adapt the palette and expressions to the song mood.
- Use real continuous movement: blinking, bounce, squash/stretch, arm gestures, head tilt, gaze, secondary motion and animated handwriting. Every character scene needs meaningful pose change, not only camera zoom. Use sparse text-only beats deliberately.

## 3. Implement and render
- Inspect the existing project first. Reuse its Remotion setup if available; otherwise scaffold a minimal React/TypeScript Remotion project. Keep timeline data separate from rendering components.
- Use frame-based deterministic interpolation, springs, SVG transforms and seeded texture/noise. No unseeded randomness, live network assets or wall-clock animations during rendering.
- Implement responsive safe-area layout, lyric reveal, character rig, doodle particles, paper texture and scene transitions. Load licensed fonts locally; check script coverage for Hindi/Gujarati and use readable fallback fonts. Avoid a generic plain sans-serif as the primary display type.
- Render a short representative preview, inspect frames and motion, correct problems, then render the entire reel. Prefer free local SVG/Remotion assets; use external generation only if necessary and authorized. Never claim zero cost for a paid service.
- Export `reel.mp4`, `timeline.json`, and editable project sources. Provide a verified path/link and summarize any limitations. If rendering fails, provide source and exact error; do not call an unrendered project a finished video.

## 4. Definition of done
Run the timeline validator and ffprobe. Watch the complete video or inspect a dense contact sheet plus representative consecutive frames. Verify word timing against audio if accessible, character consistency, meaningful motion, text legibility, no clipping, no watermark, correct duration/resolution and muted output by default. Fix issues before delivery. Do not claim a check was performed unless it was actually performed.
