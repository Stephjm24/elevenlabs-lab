# The Munroe Method

Stephan Munroe’s working notebook for turning an idea into something you can try. The first collection uses ElevenLabs to explore voice, sound and storytelling. Each experiment starts with a question. The field notes pair a result you can hear or see with a plain-language account of what happened and why it might matter.

[Visit the notebook](https://stephjm24.github.io/elevenlabs-lab/) · [Explore the project index](https://stephjm24.github.io/elevenlabs-lab/#notebook) · [Read the first field note](https://stephjm24.github.io/elevenlabs-lab/field-notes/the-ancient-tree/)

## Add an experiment

1. Copy [the experiment template](projects/_template/) to `projects/<slug>/`. Use a short, lowercase folder name with hyphens.
2. Fill in the README. Lead with the question and result. Give visitors a listening or viewing cue, include the transcript for speech, then record observations and the recipe. Keep prompts in `prompts/` and code in `src/` when relevant.
3. For an inline audio player, put a compact, pre-rendered clip under `docs/media/<slug>/` and link to that same clip from the report. Keep working assets in the project folder. For an external video or interactive demo, use its public URL.
4. Add or update its entry in [docs/projects.json](docs/projects.json). This is the source for the public project index. Array order sets display order. Give the entry a unique, stable `id` so links survive a title change. Use `status` to distinguish an idea from a published experiment. When you publish an idea, update its existing entry.

Use this example as a field guide. Replace the example slug and copy, and omit optional fields that do not apply.

```json
{
  "id": "your-experiment",
  "title": "Your experiment title",
  "status": "Published",
  "pushes": "Voice design",
  "hook": "The question you tested, in one sentence.",
  "audio": "media/your-experiment/sample.mp3",
  "caption": "What to listen for in this sample.",
  "notes": "https://github.com/Stephjm24/elevenlabs-lab/blob/main/projects/your-experiment/README.md"
}
```

Use `link` for a separate playable demo, video or agent. Use `notes` for the written report. Media paths are relative to `docs/`.

For an idea, supply an ID, title, subject (`pushes`), question (`hook`) and `"status": "Idea"`. Keep longer brainstorming in [IDEAS.md](IDEAS.md). Older entries without a status appear as published.

## Add a field note

Copy [the first field note](docs/field-notes/the-ancient-tree/index.html) to `docs/field-notes/<slug>/index.html`. Give it a title, author and date. Lead with one question and a result the reader can inspect. Describe what happened, what you think it means, and what you would test next. Include a transcript for speech, and link back to the experiment and its index. Add a link from the relevant experiment. To feature the note on the cover, update the yellow note in [docs/index.html](docs/index.html), including any measurements and labels.

## Preview the page

From the repository root, run `python -m http.server 8000 --directory docs` and open <http://localhost:8000>. The static gallery uses plain HTML, CSS and JavaScript. Check narrow and wide layouts, play any new media, and follow the report and transcript links before publishing.

## House rules

- Keep API keys in the ignored `.env` file. Public demos use pre-rendered assets or a public agent widget that needs no key.
- Prefer pre-rendered media. Give live agents a usage cap because conversations spend credits.
- Record models, voices, prompts and settings so someone else can reproduce the result.
- Use designed or library voices, or obtain consent before cloning a real person’s voice.
- Document failures. A clip that shows where the effect breaks can be as informative as the best take.
