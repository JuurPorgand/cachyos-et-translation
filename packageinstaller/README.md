# CachyOS Package Installer — Estonian translation

Upstream: [CachyOS/packageinstaller](https://github.com/CachyOS/packageinstaller),
branch `develop`. Upstream is GPL-3.0.

## File

`i18n/cachyos-pi_et.ts` — Qt Linguist TS file, 428 messages in 24 contexts.
Template generated from upstream `i18n/cachyos-pi_de.ts` at upstream commit
`d54b687dbb4d6318d22581e2bd8fc4b0b447a0de` (2026-12-15), with all translations
cleared and marked `unfinished`. Estonian uses two plural forms, already set
up on every `numerus` message.

## How upstream picks it up

No upstream code change is needed. `CMakeLists.txt` globs every translation:

```cmake
file(GLOB PI_TS_FILES CONFIGURE_DEPENDS i18n/cachyos-pi_*.ts)
```

and `src/main.cpp` loads `:/i18n/cachyos-pi_<locale>.qm` via `QTranslator`.
Dropping `cachyos-pi_et.ts` into upstream `i18n/` is the whole integration.

Note: making the curated category names from `pkglist.yaml` translatable is
tracked in upstream [PR #179](https://github.com/CachyOS/packageinstaller/pull/179).
When it merges, new strings will appear; re-sync before submitting.

## Syncing with upstream

When upstream strings change, refresh the template instead of editing by hand:

```sh
git clone --branch develop https://github.com/CachyOS/packageinstaller.git
cp packageinstaller/i18n/cachyos-pi_et.ts packageinstaller-upstream/i18n/
cd packageinstaller-upstream
lupdate . -ts i18n/cachyos-pi_et.ts   # marks new/changed strings unfinished
cp i18n/cachyos-pi_et.ts ../packageinstaller/i18n/
```

## Checking progress

```sh
python3 ../scripts/check_ts.py i18n/cachyos-pi_et.ts
```

Reports total/finished/unfinished counts and flags placeholder mismatches
(`%1`, `%n`, …) between source and translation.

## Submitting upstream

1. Finish all strings (`check_ts.py` reports 428/428, no warnings).
2. Fork `CachyOS/packageinstaller`, branch from `develop`.
3. Copy `i18n/cachyos-pi_et.ts` to the same path in the fork.
4. Open a pull request titled e.g. `i18n: add Estonian translation`.
