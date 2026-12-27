#!/usr/bin/env python3
"""Build a self-contained HTML dictionary from dictionary.txt.

Source format: one entry per line, with exactly one separator space
between the headword and its English translation.
"""
from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "dictionary.txt"
OUTPUT = ROOT / "dictionary.html"


def read_entries() -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    seen: set[str] = set()

    for line_number, raw_line in enumerate(SOURCE.read_text(encoding="utf-8").splitlines(), 1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(maxsplit=1)
        if len(parts) != 2 or not parts[1].strip():
            raise ValueError(
                f"dictionary.txt:{line_number}: expected 'headword English translation'"
            )
        headword, translation = parts[0], parts[1].strip()
        if headword in seen:
            raise ValueError(f"dictionary.txt:{line_number}: duplicate headword: {headword}")
        seen.add(headword)
        entries.append((headword, translation))

    entries.sort(key=lambda item: item[0].casefold())
    return entries


def render(entries: list[tuple[str, str]]) -> str:
    rows = "\n".join(
        f'          <tr data-headword="{html.escape(word, quote=True)}">'
        f"<td lang=\"und\">{html.escape(word)}</td>"
        f"<td>{html.escape(translation)}</td></tr>"
        for word, translation in entries
    )
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="The Orazibatha–English dictionary.">
  <meta name="theme-color" content="#172a35">
  <meta property="og:type" content="website">
  <meta property="og:title" content="Dictionary — Orazibatha">
  <meta property="og:description" content="Browse the Orazibatha vocabulary with English translations.">
  <title>Dictionary — Orazibatha</title>
  <link rel="stylesheet" href="assets/style.css">
</head>
<body>
  <header class="site-header">
    <a class="wordmark" href="./"><span class="wordmark-mark">O</span><span>ORAZIBATHA</span></a>
    <nav aria-label="Main navigation"><a href="grammar.html">Grammar</a><a href="dictionary.html" aria-current="page">Dictionary</a><a href="dictionary.txt">Source vocabulary</a></nav>
  </header>
  <main>
    <section class="page-hero">
      <p class="eyebrow">REFERENCE / 02</p>
      <h1>Dictionary</h1>
      <p>Orazibatha vocabulary with English translations. This page is generated from the plain-text source file and contains its entries directly in the HTML.</p>
    </section>
    <section class="dictionary-section" aria-label="Dictionary entries">
      <div class="dictionary-tools">
        <label class="sr-only" for="dictionary-search">Search dictionary</label>
        <input id="dictionary-search" type="search" placeholder="Search words or meanings…" autocomplete="off">
        <span class="entry-count" id="entry-count">{len(entries)} ENTRIES</span>
      </div>
      <table class="dictionary-table">
        <thead><tr><th scope="col">ORAZIBATHA</th><th scope="col">ENGLISH</th></tr></thead>
        <tbody id="dictionary-entries">
{rows}
        </tbody>
      </table>
      <p class="empty-state" id="empty-state">No matching entries.</p>
      <p class="source-note">Source: <a href="dictionary.txt">dictionary.txt</a>. The published page is a standalone HTML document; it does not fetch JSON or load vocabulary data at runtime.</p>
    </section>
  </main>
  <footer class="site-footer"><a class="footer-brand" href="./">ORAZIBATHA</a><span>Dictionary reference</span><span><a href="grammar.html">Grammar →</a></span></footer>
  <script>
    (() => {{
      const input = document.getElementById('dictionary-search');
      const rows = [...document.querySelectorAll('#dictionary-entries tr')];
      const count = document.getElementById('entry-count');
      const empty = document.getElementById('empty-state');
      input.addEventListener('input', () => {{
        const query = input.value.trim().toLocaleLowerCase();
        let visible = 0;
        for (const row of rows) {{
          const match = row.textContent.toLocaleLowerCase().includes(query);
          row.hidden = !match;
          if (match) visible += 1;
        }}
        count.textContent = visible + (visible === 1 ? ' ENTRY' : ' ENTRIES');
        empty.style.display = visible ? 'none' : 'block';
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
