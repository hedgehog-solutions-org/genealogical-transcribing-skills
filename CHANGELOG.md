# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). The version
is the one in `.claude-plugin/plugin.json`.

## [Unreleased]

### Changed

- Transcripts follow the Genealogical Document Spec 1.0 as it now stands: a book made of
  parts, records with ids, the archive reference as one optional object, no `kind`.
  `format.md`, `validate.py` and `migrate.py` are fresh copies from the spec.
- `merge.py` writes the records into one part and gives each record an id. `--append`
  adds each new record to the part it belongs to, keeps the ids of the old ones and
  sets a part that receives records back to `draft`.
- `split_parts.py` turns the one part of a метрична книга into three parts of the same
  `t.json` (births, marriages, deaths). It no longer writes three books into subfolders
  with links to the scans. Records keep their ids, so Done ticks are untouched.
- `check_books.py`, `names.py` and `score.py` read books in parts.
- The files reading agents write, one per chunk, are called chunk files, to keep them
  apart from the parts of a book.

## [1.0.0] - 2026-11-26

The first release.

### Added

- Four skills: `transcribing-scan-books` (civil registers), `transcribing-metric-books`
  (метричні книги), `transcribing-confession-lists` (сповідні розписи) and
  `transcribing-archive-core` (what they share: scripts, the format, hand sheets).
- Transcripts follow the Genealogical Document Spec 1.0: `merge.py` writes `spec` and
  refuses a header without `authors` and `license`.
- `check_books.py`, `validate.py` and `migrate.py` in the core skill's scripts.
- One published hand sheet: a clerk's skoropys of 1758.
- Packaging for Claude Code, Codex, Gemini CLI and Cursor, and a note for other agents
  (`harnesses.md`) on what Claude Code's tools and models are called there.
