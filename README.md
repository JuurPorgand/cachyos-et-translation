# cachyos-et-translation

Estonian (`et`) translations for [CachyOS](https://cachyos.org/), prepared for
contribution upstream. Maintained by the JuurPorgand organization as part of
the Porgand project — an Estonian citizen workstation overlay for KDE
Plasma 6 on CachyOS.

Each component directory mirrors the upstream repository layout, so a finished
translation can be copied into upstream at the same relative path and submitted
as a pull request without restructuring.

## Components

| Component | Upstream | Estonian status | Target path upstream |
|---|---|---|---|
| [Package Installer](packageinstaller/) | [CachyOS/packageinstaller](https://github.com/CachyOS/packageinstaller) (`develop`) | Translated — 428/428 strings, upstream draft PR [CachyOS/packageinstaller#257](https://github.com/CachyOS/packageinstaller/pull/257) | `i18n/cachyos-pi_et.ts` |
| [Wiki](wiki/) | [CachyOS/wiki](https://github.com/CachyOS/wiki) (`next`) | Planned | `src/content/docs/et/` |
| CachyOS Welcome | [CachyOS/CachyOS-Welcome](https://github.com/CachyOS/CachyOS-Welcome) (`develop`) | Completed 102/102 strings, upstream PR [CachyOS/CachyOS-Welcome#319](https://github.com/CachyOS/CachyOS-Welcome/pull/319) ready for review | — |

## Layout

```
cachyos-et-translation/
├── packageinstaller/          # mirrors CachyOS/packageinstaller
│   ├── README.md              # component notes, sync and submission steps
│   └── i18n/
│       └── cachyos-pi_et.ts   # Qt Linguist translation file
├── wiki/                      # mirrors CachyOS/wiki (planned)
├── docs/
│   └── glossary-et.md         # Estonian terminology decisions
├── scripts/
│   └── check_ts.py            # validates .ts files, reports coverage
└── .github/workflows/
    └── validate.yml           # CI: runs check_ts.py on every push/PR
```

## Workflow

1. Translate in [Qt Linguist](https://doc.qt.io/qt-6/qtlinguist-index.html)
   (`linguist packageinstaller/i18n/cachyos-pi_et.ts`) or edit the XML directly.
2. Follow the terminology in [docs/glossary-et.md](docs/glossary-et.md).
3. Validate before committing:

   ```sh
   python3 scripts/check_ts.py packageinstaller/i18n/cachyos-pi_et.ts
   ```

4. When a component is complete, copy the file to the upstream target path
   above and open a pull request against the upstream branch.

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## License

Translations are contributed under the license of their upstream project.
CachyOS Package Installer is GPL-3.0, so this repository is GPL-3.0 as well;
see [LICENSE](LICENSE).
