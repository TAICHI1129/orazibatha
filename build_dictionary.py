#!/usr/bin/env python3
"""Generate a standalone Orazibatha–English HTML dictionary from dictionary.txt."""
from __future__ import annotations
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "dictionary.txt"
OUTPUT = ROOT / "dictionary.html"

def read_entries() -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    seen: set[str] = set()
    for line_number, raw in enumerate(SOURCE.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(maxsplit=1)
        if len(parts) != 2 or not parts[1].strip():
            raise ValueError(f"dictionary.txt:{line_number}: expected 'headword English entry'")
        word, gloss = parts[0], parts[1].strip()
        if word in seen:
            raise ValueError(f"dictionary.txt:{line_number}: duplicate headword: {word}")
        seen.add(word)
        entries.append((word, gloss))
    return sorted(entries, key=lambda item: item[0].casefold())

def render(entries: list[tuple[str, str]]) -> str:
    rows = "\n".join(
        f'<tr><td lang="und">{html.escape(word)}</td><td>{html.escape(gloss)}</td></tr>'
        for word, gloss in entries
    )
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Orazibatha–English dictionary with nominal and predicative meanings.">
<meta name="theme-color" content="#111416">
<meta property="og:type" content="website">
<meta property="og:title" content="Dictionary — Orazibatha">
<meta property="og:description" content="Lexical meanings and predicative readings in Orazibatha.">
<title>Dictionary — Orazibatha</title>
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header class="site-header"><a class="wordmark" href="./">ORAZIBATHA</a><nav aria-label="Main navigation"><a href="grammar.html">Grammar</a><a href="dictionary.html" aria-current="page">Dictionary</a></nav></header>
<main>
<section class="page-hero"><p class="eyebrow">REFERENCE / DICTIONARY</p><h1>Dictionary</h1><p>Each entry gives its nominal meaning and its predicative reading.</p></section>
<section class="dictionary-section" aria-label="Dictionary entries">
<div class="dictionary-tools"><label class="sr-only" for="dictionary-search">Search dictionary</label><input id="dictionary-search" type="search" placeholder="Search words or meanings…" autocomplete="off"><span class="entry-count" id="entry-count">{len(entries)} ENTRIES</span></div>
<table class="dictionary-table"><thead><tr><th scope="col">ORAZIBATHA</th><th scope="col">ENGLISH</th></tr></thead><tbody id="dictionary-entries">
{rows}
</tbody></table><p class="empty-state" id="empty-state">No matching entries.</p>
</section>
</main>
<footer class="site-footer"><span class="footer-brand">ORAZIBATHA</span><span>Dictionary reference</span><span><a href="grammar.html">Grammar →</a></span></footer>
<script>
(() => {{
 const input=document.getElementById('dictionary-search');
 const rows=[...document.querySelectorAll('#dictionary-entries tr')];
 const count=document.getElementById('entry-count');
 const empty=document.getElementById('empty-state');
 input.addEventListener('input',()=>{{
  const q=input.value.trim().toLocaleLowerCase();let n=0;
  for(const row of rows){{const match=row.textContent.toLocaleLowerCase().includes(q);row.hidden=!match;if(match)n++;}}
  count.textContent=n+(n===1?' ENTRY':' ENTRIES');empty.style.display=n?'none':'block';
 }});
}})();
</script>
</body>
</html>
'''

if __name__ == "__main__":
    entries = read_entries()
    OUTPUT.write_text(render(entries), encoding="utf-8")
    print(f"Generated {OUTPUT.name} with {len(entries)} entries.")
