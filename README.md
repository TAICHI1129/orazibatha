# Orazibatha

Orazibatha is a predicate language with systematic semantic word formation and explicit argument structure.

## Documentation

- [Grammar](grammar.html)
- [Dictionary](dictionary.html)

## Repository structure

| Path | Purpose |
|---|---|
| `index.html` | Project homepage |
| `grammar.html` | Grammar reference |
| `dictionary.txt` | Plain-text vocabulary source |
| `dictionary.html` | Generated standalone HTML dictionary |
| `build_dictionary.py` | Dictionary HTML generator |
| `.github/workflows/build-dictionary.yml` | Automatic dictionary build |
| `assets/style.css` | Shared site stylesheet |

## Updating the dictionary

Edit `dictionary.txt`, adding one entry per line. Each line consists of a headword, one space, and its English entry:

```text
word nominal meaning / x is a predicate gloss
```

Commit the change to the `main` branch. GitHub Actions sorts the entries and regenerates `dictionary.html`. The published dictionary contains all entries directly in the HTML and requires no runtime data request.

## License

No reuse license has been declared.
