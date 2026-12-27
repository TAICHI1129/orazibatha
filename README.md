# Orazibatha

Orazibatha is a developing language project focused on systematic semantic classification and compact expression. Its design combines structured word formation, positional interpretation, and a logically organized grammatical system.

The project is documented in English so that readers outside the development process can consult the current specification.

## Documentation

- **[Grammar](grammar.html)** — phonology, orthography, word classes, semantic values, and established word-formation rules.
- **[Dictionary](dictionary.html)** — the published Orazibatha–English vocabulary.
- **[Dictionary source](dictionary.txt)** — the plain-text source used to generate the HTML dictionary.

## Project structure

| Path | Purpose |
|---|---|
| `index.html` | Project homepage |
| `grammar.html` | Current grammar reference |
| `dictionary.txt` | Authoritative plain-text vocabulary |
| `dictionary.html` | Generated, self-contained dictionary page |
| `build_dictionary.py` | Dictionary HTML generator |
| `.github/workflows/build-dictionary.yml` | Automatic dictionary build workflow |
| `assets/style.css` | Shared responsive design |

## Updating the dictionary

Edit `dictionary.txt`. Each non-empty line contains a headword followed by its English translation:

```text
word English translation
anotherword another English translation
```

Commit the change to `main`. GitHub Actions runs `build_dictionary.py`, sorts the entries alphabetically, writes a complete HTML document to `dictionary.html`, and commits the generated page. The published dictionary does not fetch JSON or load its vocabulary from an external data file at runtime.

The generator rejects malformed lines and duplicate headwords.

## Specification status

The grammar page distinguishes established rules from areas that remain under development. In particular, the complete sentence syntax and some detailed interpretation rules have not yet been finalized. They are intentionally not presented as settled grammar.

## License

No reuse license has been declared yet. Unless a license is added, the repository contents are not granted an open-source reuse license by default.
