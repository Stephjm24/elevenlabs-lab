# Copilot, explained: two films and a deck

*Emma, the presenter in both films, is a fictional, AI-generated guide. Her voice and lip-synced video were made with ElevenLabs. Every example, name, date and figure on screen is invented. The public copies here have the organisation's logo removed.*

## What I tested

Could an AI presenter carry a training session's explanations well enough that the live part can focus on what's actually available, rather than on what AI is?

I built two short films and a slide deck for a Microsoft Copilot awareness session with a Chief Nurse directorate in an NHS trust. The first film answers three practical questions: what can I open today, what could I use it for, and where do I go when my team needs more? The second shows how to turn a familiar task into an AI use case, starting from a blank page. The deck sits around both films and shows people the real screens they'll use.

Everything was built in one long working session over two days, in conversation, with a review after every version. Every change came from the person who'd be presenting it.

## Watch the result

- [Field note: how the films and the deck were built, version by version](https://stephjm24.github.io/elevenlabs-lab/field-notes/copilot-explained/)
- [Video 1: Copilot, explained (5:17, 720p)](../../docs/media/copilot-explained/video-1-copilot-explained.mp4)
- [Video 2: from a blank page to a use case (4:35, 720p)](../../docs/media/copilot-explained/video-2-blank-page-to-use-case.mp4)
- Full-size downloads (1080p videos, the final deck with both films embedded, and both earlier drafts) are on the [release page](https://github.com/Stephjm24/elevenlabs-lab/releases/tag/copilot-explained-v1).

| Piece | Versions | What changed along the way |
| --- | --- | --- |
| Video 1 · Copilot, explained | 5 | Voice-over and motion graphics → white background and product icons → Emma on screen and source tracing → no glitches, Emma explains the sources → reworded ground rules |
| Deck | 2 drafts + final | Prompt-heavy lecture → screenshot-led tour of what's available → both films embedded, click-by-click builds, full speaker notes |
| Video 2 · Blank page to use case | Review cut + final | Still-portrait cut with one tidy map → lip-synced Emma, and a map that grows as you ask the people who own each step |

## What I noticed

- **What worked.** Drawing every word, number and icon as a graphic, timed to the narration, kept the films readable and correctable. A change to the screen never cost credits. Only changes to Emma's words did.
- **What worked.** Showing the source was more convincing than saying it. In version 5 the original meeting notes open next to the table, and the date visibly lifts out of the notes and into the right cell.
- **Where it broke.** Emma glitched whenever she had nothing to say. To fill silent gaps, I'd looped a few frames of her back and forth, and it looked like a twitch. Resting on a still of her portrait, with a short blend into and out of each clip, fixed it.
- **Where it broke.** A seven-second pause, added so the source documents could open, left Emma silent on screen. It read as a mistake. The fix was more narration, which meant a new voice take and a new lip-sync clip for that scene.
- **Where it broke.** Any change to Emma's words is expensive. A one-sentence change to the ground rules meant regenerating a whole scene of talking-head video.
- **What I'd try next.** Lock the script before generating any lip-sync, and plan where the presenter pauses at the script stage instead of the edit.

## How I made it

| Detail | Value |
| --- | --- |
| Voice | ElevenLabs "Emma" (warm British narrator), voice ID `D7z79vU4lfGD0bWMzJSs`, model Eleven v4, one generation per line |
| Presenter | A fictional portrait (option 1 of 4, AI-generated in ElevenLabs), lip-synced with HeyGen Avatar 6 at 1080p inside an ElevenLabs flow. Prompt: "Warm, conversational delivery with natural head nods and engaged eye contact. Subtle smiles between phrases. Calm, professional energy." |
| Graphics | Python (Pillow) motion graphics at 1920 × 1080, 25 fps, composited with ffmpeg. Content is scaled to 80% to clear the presenter box. |
| Deck | Built as a .pptx with fade transitions, click-by-click builds and full speaker notes. Screenshots come from Microsoft's own training material. |
| Product icons | Microsoft's Power Platform icon pack and the Copilot Success Kit on Microsoft's adoption site. They aren't redistributed in this repo. |
| Credits used | Video 1: about 2,200 for the voice, then about 84,500 (full price) for Emma's eight clips, about 20,000 for the new scene 4 clip and about 11,000 for the new scene 7 clip. A 50% promotion applied to most of these. Video 2: about 2,800 for the voice and about 156,000 for ten lip-synced clips. |

1. Video 1's narration was written scene by scene from research notes and generated in ElevenLabs. Motion graphics were then timed to the words. See [`prompts/video-1/`](prompts/video-1/) for the first script and the full scene-by-scene records of versions 4 and 5.
2. Each version of Video 1 has its own render code in [`src/video-1/`](src/video-1/). `scenes.py` draws each scene, `render.py` renders frames, and `comp.py` (from v3) composites Emma's intro and presenter box.
3. Video 2 reused the same pipeline. [`prompts/video-2/`](prompts/video-2/) holds both scripts, and [`src/video-2/`](src/video-2/) both drafts.
4. The public copies were made with [`src/publish/debrand.py`](src/publish/debrand.py), which paints out the logo frame by frame, and [`src/publish/debrand_deck.py`](src/publish/debrand_deck.py), which removes the logo, the values line and the organisation's name from the decks.

The scripts expect a working folder such as `/root/work/v5/` and the icon and portrait files beside them, so they record how it was done rather than running as-is.

### What I took out before sharing

- **The organisation's logo and values line.** These were on every content scene and on the title and end cards. They're painted out of the public copies of both films, and removed from the decks.
- **The organisation's name in the decks.** Phrases like "at [the trust]" were reworded to "here" or "at work".
- **Still in the films.** Emma says the organisation’s name once, near the end of Video 1, and a few on-screen labels name it. Changing her words would mean new lip-sync clips, so those stay. The scripts and render code are kept as they were written.
