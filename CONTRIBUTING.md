# Contributing

## Translating

- Work on one component at a time; each component directory mirrors its
  upstream repository layout.
- Use Qt Linguist where possible — it preserves the TS file structure and
  shows source context. Direct XML edits are fine if validation passes.
- Keep placeholders (`%1`, `%2`, `%n`, HTML tags) exactly as in the source.
- Follow [docs/glossary-et.md](docs/glossary-et.md) for terminology; propose
  changes there in the same pull request as the strings that need them.
- Mark a string finished only when it reads naturally in Estonian UI context,
  not as a literal word-for-word rendering.

## Validating

```sh
python3 scripts/check_ts.py packageinstaller/i18n/cachyos-pi_et.ts
```

CI runs the same check on every push and pull request. A file may be merged
here while still incomplete, but placeholder mismatches must be fixed.

## Submitting upstream

Finished components are copied to their upstream target path (see the table
in [README.md](README.md)) and submitted as a pull request to the upstream
project under its license. Update the component README with the upstream PR
link once opened.
