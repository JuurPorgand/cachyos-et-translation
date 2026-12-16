# Estonian terminology glossary

Decisions for consistent Estonian UI wording across CachyOS components.
Status: initial proposals — confirm or adjust as translation proceeds.

| English | Estonian | Notes |
|---|---|---|
| package | pakett | |
| install (verb) | paigaldama | noun: paigaldamine; matches existing CachyOS Welcome Estonian |
| uninstall / remove | eemaldama | |
| update (noun) | uuendus | verb: uuendama |
| upgrade | versiooniuuendus | system upgrade: süsteemi uuendamine |
| repository | tarkvarahoidla | short form in tight UI: hoidla |
| settings | seaded | |
| download | alla laadima | noun: allalaadimine |
| search | otsing | verb: otsima |
| category | kategooria | |
| application / app | rakendus | |
| build (verb) | ehitama | AUR package builds |
| dependency | sõltuvus | |
| cache | vahemälu | |
| cancel | tühista | button labels: imperative, no period |
| apply | rakenda | |
| save | salvesta | |
| close | sulge | |

Conventions:

- Button labels use the imperative (`Installi`, `Tühista`), sentence case.
- Keep product names untranslated: CachyOS, Arch, AUR, Flatpak, AppImage,
  KDE Plasma, Brave, Proton.
- Use „ “ Estonian quotes in prose where quoting is needed.

## Acronym rule (2026-12-17)

English acronyms that lose accuracy in Estonian are spelled out in square
brackets after the acronym, e.g. `DoT [DNS over TLS]`,
`AUR-i [Arch User Repository] pakett`. "Over" in such names is translated
as "üle" in the Estonian part: `DNS üle TLS-i (DoT [DNS over TLS])`.
Exceptions: tabs, badges, search placeholders and other very short labels
where the expansion would break the UI. PKGBUILD and .SRCINFO get an
Estonian explanation instead, since they are file names, not acronyms:
`PKGBUILD [paketi ehitusskript]`, `.SRCINFO [paketi metaandmete fail]`.
Translations are plain text: no Markdown, and markup (`<i>`) only where the
specific UI element renders it.
