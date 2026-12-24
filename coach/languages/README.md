# Language files

The instructions are in English, the coach speaks the user's language. A language works even without a file here; a file makes it sound natural.

- `<code>.md`: how to address the user, tone, vocabulary, chat titles, fixed phrases. The coach reads it before its first message.
- `<code>/<skill>/<file>.md`: approved sentences for one skill file, under the same headings. Optional.
- `program/templates/<code>/`: the user's empty files and the calendar reminder. Same markers, keys and file names as in `en`.
- The overview: a block with the same keys in `TEXTS` in `program/templates/overview-2.html`.
- The website and the installer: a block in `web/texts.json`.

Adding a language: start with `<code>.md`, written by a native speaker. Don't translate the English sentences word for word; write what a person would say
aloud.
