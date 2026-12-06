---
name: create-classic-romance-reels
description: Create original, song-driven romantic reels and animated music videos with a classic illustrated film aesthetic. Use for romantic song visuals, Instagram Reels, animated love stories, reference video breakdowns, lyric-to-scene timing, expression animation, cinematic motion graphics, Remotion romantic edits, or silent video masters for platform audio.
---

# Classic Romance Reels

Build the edit around what the song is saying and what the characters visibly do about it. Default to original 2D or 2.5D illustration with a classic film feel, two expressive leads where the story calls for them, and a visual arc with an ending. Adapt the setting, story, palette, pacing, and motifs for each song.

## 1. Establish the song and deliverable

- Use the attached song or video, any supplied lyrics or translation, reference assets, desired mood, duration, format, and audio instructions. Default to a 25–35 second excerpt and 1080 × 1920 at 30 fps for a Reel. Honor an explicit excerpt, full song, landscape ratio, or silent video request.
- Inspect a reference across the full visual run. Compare wide shots, expression close-ups, prop inserts, camera movement, environmental motion, typography, and the opening and ending. Read [Reference breakdown](references/reference-breakdown.md) when using the two original references as style anchors.
- Use a local copy of the song or temp track to time the edit. With only a title or inaccessible audio, write a timing-marked concept or a clearly labeled temp-timed animatic if needed. Exact song synchronization requires actual audio or reliable timecodes.
- Mark an opening cue, phrase starts and ends, lyric stresses, instrumental turns, chorus arrival, and decay using playback when available. Verify lyric meaning against supplied text, translation, or reviewed transcription where possible. When playback or lyric verification is unavailable, use measured cues and label any inferred timing. With FFmpeg and NumPy, run `python3 <skill-dir>/scripts/map_audio.py clip.mp4 --start 8 --duration 30 > audio-map.json`. The start offset is in source seconds. Output times are excerpt-relative, loudness is in dBFS, and attack strengths are relative to the excerpt. Verify promising attacks against the phrasing or audio when possible.

## 2. Write the visual story and cues

- Pitch a one-sentence premise and a visible change in the relationship. Give each phrase a story job. A first meeting might move from curiosity to mutual recognition. An aching song might move from routine to an absence the viewer can see.
- Pick one location or recurring object that fits the lyrics. Introduce it early, give it to the characters to act on, and let an altered version carry the ending. Select fresh leads, staging, actions, and compositions for each new song. Use supplied footage for an edit when that is the request. In an original video request, derive the visual language from the reference and create fresh imagery, story beats, and layouts.
- Build a cue sheet with `excerpt in/out | source cue or verified lyric intent | framing | visible action and reaction | environmental layer | cut or transition | text`. Use the source offset once to keep the track and picture aligned. Leave time for a reaction after a key action. Let the refrain bring a visual payoff or return to the motif with new meaning.
- In the first 1–2 seconds, establish the relationship or show an object in motion. Give important reveals room to read. End on the visual consequence of the story or an intentional loop. Match the ending's hold to the music.

## 3. Direct the look and acting

- Build depth with readable silhouettes, a painted or softly graded background, middle-ground action, and a foreground layer where it helps. Use a small palette with a deliberate accent and consistent light direction. Choose period and cultural details that fit the song or brief. Use elements such as rain, dust, candle flicker, petals, or water reflections where they belong in the scene.
- Design a small cast sheet before making shots. Lock faces, hair, silhouettes, scale, recurring clothing and props, and keep eyelines and screen direction coherent across connected cuts. Ground feet and hands, and keep object positions continuous through inserts.
- Animate intention, action, and response. Direct the eyeline before a hand reaches, let a blink or slight brow lift mark recognition, and ease out after a touch or withdrawal. Stage a visible change in expression using gaze, brow, mouth corners, head angle, or a breath. Offset reaction timing between leads. Keep gestures restrained enough to read on a phone. On a held shot, use clear character acting or an environmental change.
- Alternate establishing wides, two-shots, close reactions, and meaningful detail inserts. Motivate pushes and pans with what is being revealed. Use clean cuts for a new action or musical phrase, match cuts for related shapes or gestures, and soft dissolves for memory or elapsed time. Keep effects and overlays clear of faces and hands.
- Keep the picture clean by default. Add a title or lyric overlays when requested. Use supplied or verified wording, the intended script, phrase-length lines, and consistent placement. Typeset with a font that supports the language, preserve Indic shaping or right-to-left flow, and check preview frames for glyphs, contrast, and platform UI clearance.

## 4. Produce and check the work

- For an editable layered animation, prefer Remotion when available and follow [Rendering and review](references/rendering-and-review.md). For footage or generated motion clips, use the available editor or FFmpeg for assembly and recreate any cue-critical pose or overlay with controllable layers. Choose a tool that can deliver the requested motion. Describe any limitation that materially changes the result.
- For a video request, finish with a playable render and a clear link or attachment. For a breakdown, prompt, or storyboard request, deliver that artifact. Include editable project files, separate caption files, or multiple video masters when requested. Use the supplied track as the only audio by default. For a silent master, omit the audio stream and preserve frame timing for the platform track.
- Review the rendered first and last seconds, the audio join, at least one expression close-up, each major cue, and each text overlay. Match cuts to their intended phrase or gesture. Correct expression glitches, framing, drifting hands and props, repeated shots that add no story, and UI overlaps. Verify duration, dimensions, fps, and audio-stream presence using the exported file. State if any timing is approximate.
