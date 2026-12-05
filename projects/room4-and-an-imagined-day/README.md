# Room 4 and an imagined day: AI voice and video experiments

*All voices, pictures and motion in this video are AI-generated. Voices were made with ElevenLabs. Every person, place and number is fictional. This is work in progress.*

## What I tested

Could AI voice and video carry a short teaching story well enough to show a method, rather than just describe it?

I made these clips for a session with senior nursing leaders on how to adopt AI safely. The session's message was "start with the work, not the tool": understand a problem with the people who do the work, then let evidence decide whether AI helps. Instead of bullet points, I tried short scenes with a fictional cast, an AI version of my own voice as narrator, and graphics added in the edit.

They aren't perfect, and that's the point of sharing them. I'm still learning what these tools do well and where they break.

## Watch the result

[Watch the full video (about 10 minutes, 720p)](../../docs/media/room4-and-an-imagined-day/room4-and-an-imagined-day.mp4) · [Read the field note: how the pieces were built, where they broke and what was taken out](https://stephjm24.github.io/elevenlabs-lab/field-notes/room4-and-an-imagined-day/)

| Section | What it shows | Label |
| --- | --- | --- |
| Opening cards | What these are, why they were made and how | |
| **Part 1 · Room 4** | A fictional outpatient clinic moves room, and some patients arrive at a locked door. Three films walk through five discovery steps: ask a better question, hear both sides of the handover, map the work as it really happens, count it and ask who's missing, and compare options, including ones that don't use AI. | Invented figures |
| What happened next | The result row the audience saw live: the AI check found more problems but took longer and raised more false alarms | Invented figures |
| **Part 2 · An imagined day** | Five short scenes: a discharge that doesn't line up, a research nurse checking study criteria, a patient's call about a clinic move, the assistant repairing a misheard answer, and a team rehearsing winter escalation plans | Imagined |
| Closing card | What's still rough, and why it's shared anyway | |

Captions are burned into every scene.

## What I noticed

- **What worked.** Short dialogue between a fictional nurse and an assistant made the "person stays in control" idea easy to see. Adding maps, numbers and labels as clean graphics, not generated text, kept them readable.
- **Where it broke.** Some motion clips drift or move oddly, a few voices change slightly in pace and pitch between lines, and timing between narration and graphics isn't always tight.
- **What I'd try next.** Narrate the linking cards instead of using text, and test lip-sync for one close-up scene.

## How I made it

| Detail | Value |
| --- | --- |
| Voices | ElevenLabs. A fictional cast of designed and library voices, plus an AI version of my own voice as narrator in Part 1, used with my consent and disclosed on screen |
| Pictures and motion | AI-generated stills and image-to-video clips in one painted style |
| Graphics and captions | Drawn in Python (Pillow) and composited with ffmpeg |
| Credits used | Not recorded for this compilation |

1. Each scene was built separately: narration and dialogue in ElevenLabs, motion clips from style-matched keyframes, then graphics and captions laid over the footage.
2. For this compilation, `src/cards.py` draws the opening, linking and closing cards, and `src/fixp3.sh` removes an organisation name from the title card of each imagined-day scene.
3. `src/running-order.txt` lists the segments in order. They were joined with ffmpeg's concat demuxer and encoded at 720p.
