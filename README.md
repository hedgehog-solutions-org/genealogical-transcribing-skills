# Transcribing skills

Agent skills that turn a folder of scans of an archive book into a transcript: one JSON file with every record of the book, in which
every reading the model was not sure of is marked for a person to check.

It reads three kinds of books:

| Skill | The book |
|---|---|
| `transcribing-scan-books` | Civil registers (акти ЗАГС): births, marriages, deaths on Soviet-era forms |
| `transcribing-metric-books` | Метричні книги: church births, marriages and deaths, in a table or as running entries in скоропис |
| `transcribing-confession-lists` | Сповідні розписи: a parish's yearly list of households |

A fourth skill, `transcribing-archive-core`, holds what they share: the scripts, the
format, and hand sheets (a scribe's letter forms, cut from his own pages).

The transcript is written in the
[Genealogical Document Spec](https://github.com/hedgehog-solutions-org/genealogical-document-spec),
and it is made to be checked against the scans in
[Reviewer](https://github.com/hedgehog-solutions-org/reviewer), a desktop app.

## Installing

The skills run in a coding agent: a program that can open the scans on your computer,
run scripts and start helper agents. They do not run in a chat window (ChatGPT, the
Gemini app, claude.ai), which cannot do those things.

They were written and measured with Claude Code. In the other agents the same skills
load, and a note inside them (`harnesses.md`) says what each Claude Code tool is called
there, but reading quality with other models has not been measured: check the first
spread against the scan before a long run.

**Claude Code**

```
/plugin marketplace add hedgehog-solutions-org/genealogical-transcribing-skills
/plugin install transcribing@hedgehog-solutions
```

**Codex** (OpenAI; CLI 0.125 or newer)

```
codex plugin marketplace add hedgehog-solutions-org/genealogical-transcribing-skills
```

Then run `codex`, type `/plugins`, open Hedgehog Solutions and install Transcribing.
The skills start helper agents: turn on `multi_agent = true` under `[features]` in
`~/.codex/config.toml`.

**Gemini CLI**

```
gemini extensions install https://github.com/hedgehog-solutions-org/genealogical-transcribing-skills
```

**Any other agent that reads Agent Skills** (Cursor, GitHub Copilot CLI, OpenCode and
others)

```
npx skills add hedgehog-solutions-org/genealogical-transcribing-skills
```

or by hand: clone the repository and copy or link the four folders in `skills/` into
`~/.agents/skills/`. Keep the four together: three of them use the scripts of
`transcribing-archive-core`, which they expect beside them.

Everywhere you also need Python 3.10 or newer with Pillow (`pip install pillow`).

## Using

1. Put the scans of one book in a folder of their own (.jpeg, .jpg or .png).
2. Ask your agent: «transcribe the book in path/to/folder». The skill for that
   kind of book takes over. It asks for your name, e-mail and the licence you give the
   transcript under: the format records who made a transcript and on which terms.
3. The result is `t.json` in the same folder. Open the folder in Reviewer and settle the
   marked readings.

The reading is done by agents, one per spread, and checked by the session that
dispatched them. With Claude, a hard hand costs about 110–150 thousand tokens per spread;
the skill says how many spreads there are and asks before a long run.

## What is in a transcript

```json
{
  "type": "birth",
  "year": 1946,
  "no": "16",
  "date": "14.06.1946",
  "scans": ["120645240_00346"],
  "fields": {
    "child": "Бугай Олег",
    "father": "Бугай __Петер__ Тарасович, 26 років",
    "notes": "зав. медпункту ~~Сарман~~; підпис [unreadable]"
  }
}
```

`__…__` is an uncertain reading, `~~…~~` a guess from a few strokes, `[unreadable]`
a place where nothing could be read.

## Hand sheets

`skills/transcribing-archive-core/hands/` holds published hand sheets: words and digits
cut from the pages of one scribe, each with a reading a person confirmed. After
reviewing a book you can build one for its scribe and add it here with a pull request;
`hands/README.md` says how. The images are pieces of archive scans: send only what you
may pass on.

## Development

```
claude --plugin-dir .                                      # try the plugin from this folder
codex plugin marketplace add ./                            # the same for Codex
gemini extensions link .                                   # and for Gemini CLI
claude plugin validate .                                   # check the manifests
python3 -m unittest discover -s skills/transcribing-archive-core/scripts
ruff check .
```

`format.md`, `scripts/validate.py` and `scripts/migrate.py` in the core skill are copies
from the spec repository; change them there and copy them again.

The skills must stay readable by every agent: no `${CLAUDE_…}` variables, and anything
that names a Claude Code tool has a line in `harnesses.md`. CI checks the first.

To release: set the same version in `.claude-plugin/plugin.json`,
`.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json` and `gemini-extension.json`, add a section to
`CHANGELOG.md`, merge, and run the "Release" workflow. People who installed the plugin
get the new version with `claude plugin update transcribing@hedgehog-solutions`.

## Licence

[MIT](LICENSE). Made by [Hedgehog Solutions](https://github.com/hedgehog-solutions-org).
