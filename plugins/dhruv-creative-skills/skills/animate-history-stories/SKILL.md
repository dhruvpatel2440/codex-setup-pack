---
name: animate-history-stories
description: Create original widescreen animated history stories in the reference format of the PruClips Longewala film. Use when the user asks for the same type of Hindi or Gujarati storytelling video, a landscape history reel, a voiceover and sound design, an animated historical explainer, scene prompts, a shot-by-shot edit plan, or a finished video in this format.
---

# Animate History Stories

Use the seven-minute film and the 29-second excerpt as one reference. Apply the storytelling and production decisions to the user's new subject. Read [the reference film notes](references/reference-film.md) for the measured pacing, edit points, layout and full story clock. Read [the production guide](references/production-guide.md) for performance, original cast design, motion prompts, the sound mix and a worked Gujarati scene.

## Set the brief

Use the topic, treatment, language, runtime, aspect ratio, audience and deliverable already requested. For “same as the reference,” default to seven minutes, spoken Hindi, landscape 16:9 and an original outlined cartoon diorama. Write Gujarati in Gujarati script when requested. An explicit portrait, duration, language or platform brief takes precedence. Keep a landscape reel landscape. When a topic is the only missing ingredient, ask for the topic. If historical sources disagree, qualify the claim and keep the story moving. For folklore or fiction, label the treatment appropriately.

## Write the timed story

1. Find the central decision and a concrete clue, object or image that means something different by the end. Verify dates, names, numbers and reported speech for the new subject from reliable sources. Keep source notes apart from the spoken script. Use documented words for a historical character’s direct dialogue. Let the narrator paraphrase when the exact words are unknown. Source the new episode independently of the style reference.
2. Open inside the situation. In the first few lines, contrast the stakes, plant the clue, and promise a specific reveal. Let us glimpse the outcome before rewinding to the time and place. Develop a discovery through a person's viewpoint, make the choice and its consequence clear, then pay off the clue and closing image. Use an audience question only if it fits the requested format. For a biography spanning many years, anchor in one event and select the backstory that explains the decision.
3. Run `python3 scripts/plan_timing.py 420` from the skill directory for a full-length starting plan; substitute the user's duration in seconds. A 3:15 landscape adaptation uses `195`. Set `--wpm` from a timed read when possible. The reference is about 159 words per elapsed minute. Use that only as a first Hindi estimate. For another language, time a representative passage before locking the word budget. Shrink a short edit by removing detours and extra names. Keep the closing payoff and a natural delivery.
4. Write a continuous, speakable script with an actual ending. Put cues and directions into a separate track. When the user asks only for a script or prompt, deliver that item at the requested level of detail.

## Direct the film

- **Voice and sound.** Direct one main storyteller. Mark the word that carries each contrast, one pause before a reveal and the point where the voice softens. Plan music, ambience, effects and silence independently against the words. Anchor the mix on centered, intelligible speech. Use the production guide's audition settings as adjustable choices. Preserve a user-specified authorized voice ID exactly.
- **World and staging.** Build a clean 16:9 cartoon diorama with round-headed figures, simple silhouettes, drawn outlines and readable depth. Lock recurring faces, costumes, palette and set landmarks before generating shots. Establish scale in a wide, isolate the reaction in a tighter shot, and let one foreground element slide past the camera for parallax. Reserve the sharpest light or color change for the promised reveal.
- **Edit and typography.** Use motivated hard cuts, a few seconds per readable action and recurring angles. Add a compact date/place strip after the hook, a tabletop map when geography matters, or a contrasting character card when introducing a key person. Compose exact labels in the edit. Deliver subtitles separately or burn them in according to the brief. Keep the clean frame free of playback controls and capture bars.
- **Voice-to-picture handoff.** Share timestamps across narration, shots, editorial text and sound. Align the cut on the revealing noun, action or reaction. Write camera starting position, move, ending frame and continuity anchor for each generation prompt. Avoid carrying period-specific props or desert imagery into an unrelated episode.

## Deliver and verify

For a **production pack**, give the runtime and language, clean voiceover, performance and mix direction, consecutive shot sheet covering the full runtime and reusable shot prompts. Deliver audio-only or visual-only requests in their requested scope. For a **finished video**, produce or source original visuals and audio, assemble the timeline, render the requested master with the tools available, and verify the output file by inspection. Match the brief on publication and distribution.

Check that the very first question has an onscreen answer, each introduced person is identifiable, and at least one return shot has changed meaning. Audit scene coverage to the last second, read the narration aloud or time an actual take, inspect the small labels at phone size, and listen for music masking the words. Distinguish a draft or animatic from a finished render; identify any missing asset if it blocks completion.
