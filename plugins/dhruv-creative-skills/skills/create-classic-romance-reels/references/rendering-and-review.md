# Rendering and review

## Direct motion to fit the song

| Song direction | Possible story engine | Motion and framing |
| --- | --- | --- |
| First love or playful affection | A dropped glove, wrong delivery, or shared game creates an excuse to meet. | Open on the action, use shorter exchanges and clear response poses, then hold one reaction at the hook. |
| Longing or separation | A familiar routine repeats around an empty place or an object that changes hands at different times. | Hold negative space, use fewer cuts and more purposeful motion, and choose an ending that follows the lyric's emotional direction. |
| Reunion or mature love | Show a shared habit, gesture, or place change meaning when someone returns. | Give recognition time to register, close the physical distance in stages, and save the widest or quietest shot for after contact. |

For example, let a tailor hold a chalk mark while waiting for a customer who has left town. Show the chalk stop mid-stroke on a held vocal and let the tailor brush away the mark on the instrumental release. For a playful song, use a record-shop customer and shopkeeper silently trading picks. Cut between each selection and the other's reaction, then use a shared smile after the chorus begins. Change the premise with the song.

## Remotion implementation

- Make one scene per story beat with shared cast assets, layer style, and style tokens. Use separate movable head, eyes, mouth, shoulders, hands, and accessory layers when the shot calls for them. Keep background, ambient motion, actors, foreground, and typography independently controllable. Use layered artwork or pose-to-pose animation with replacement drawings when rotation alone would distort the face or limbs.
- Convert approved excerpt-relative cue seconds into frames once with `Math.round(seconds * fps)`. Keep scene start and end frames explicit and derive durations as end minus start. Drive animation from local frame time with deterministic interpolation and seeded particle positions. Use the same timeline to render a preview and final export.
- Commit the most important acting first. For a reaction close-up, place gaze change and breath before or after the lyric stress according to the character's intention. Keep facial asymmetry mild and consistent. Preview the start, contact or reveal frame, reaction hold, and cut. Make contact poses line up before polishing camera and ambience.
- Use a local pretrimmed track or trim the source exactly once. Match picture and audio length and preserve room for a tail if the edit needs it. Add type as a controllable layer and wait for fonts to be ready in render. Favor clean hard cuts and restrained composite transitions. Preview UI-safe placement on a phone-sized screen.
- Export a portrait H.264 MP4 at the requested fps for general playback, with AAC when soundtrack is embedded. Preserve video timing across an audio and silent pair. Use a consistent filename indicating which master includes audio. Full-song edits can carry repeat motifs through multiple verses while giving each refrain a new story development.

## Review in order

1. Play through with audio when possible. Verify that the first action is legible, the lead's eyeline and expression progress through the story, and the last image has time to register.
2. Scrub around the first cut, gesture, refrain, scene changes, and final frame. Check alternate eyelines, limb contact, prop scale, backdrop depth, abrupt easing, motion continuity, and loop seam if requested.
3. Inspect any text in the target aspect ratio. Check full clusters and ligatures for Hindi, Gujarati, or Punjabi when used, and joining and direction for Urdu and Shahmukhi. Keep type short enough for its display window. Review large text at phone scale with platform overlay space around the top, bottom, and right edge.
4. Verify the export with `ffprobe`, confirm exact duration and audio stream presence, and spot-check decoded frames including an expression and the ending. When direct audio review is unavailable, compare the source offset and target cue frames against the rendered timestamps and disclose that the sync review was measurement-based.
