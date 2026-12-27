# Orazibatha

Orazibatha is a systematic language built around semantic classification, positional word formation, and logically marked grammatical relations.

## Documentation

- **[Grammar](grammar.html)** — the sound system, orthography, word classes, semantic systems, numerals, and sentence grammar.
- **[Dictionary](dictionary.html)** — the Orazibatha–English vocabulary.
- **[Dictionary source](dictionary.txt)** — the plain-text source from which the published dictionary is generated.

## Repository structure

| Path | Purpose |
|---|---|
| `index.html` | Project homepage |
| `grammar.html` | Grammar reference |
| `dictionary.txt` | Authoritative vocabulary source |
| `dictionary.html` | Generated standalone HTML dictionary |
| `build_dictionary.py` | Dictionary HTML generator |
| `.github/workflows/build-dictionary.yml` | Automatic dictionary build |
| `assets/style.css` | Shared responsive design |

## Updating the dictionary

Add one entry per line to `dictionary.txt`. Each line consists of a headword, one space, and its English translation:

```text
word English translation
anotherword another English translation
```

Commit the change to the `main` branch. GitHub Actions runs the generator, sorts entries alphabetically, and commits the complete `dictionary.html` page. The published dictionary contains its entries directly in HTML and does not fetch JSON or external vocabulary data at runtime.

The generator checks for malformed entries and duplicate headwords.

## License

No reuse license has been declared. All rights remain with their respective rights holders unless a license is added.
