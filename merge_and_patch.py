import json, re, pathlib

# --- Step 1: Merge chameleon into y5 ---
y5 = json.loads(pathlib.Path('hummingbird_vocab_y5.json').read_text(encoding='utf-8'))
cham = json.loads(pathlib.Path('hummingbird_chameleon_words.json').read_text(encoding='utf-8'))

seen = {w['headword'].lower() for w in y5['words']}
added = 0
for w in cham['words']:
    if w['headword'].lower() not in seen:
        y5['words'].append(w)
        seen.add(w['headword'].lower())
        added += 1

y5['meta']['count'] = len(y5['words'])
pathlib.Path('hummingbird_vocab_y5.json').write_text(
    json.dumps(y5, ensure_ascii=False, indent=2), encoding='utf-8')
print(f"Merge done: added {added} chameleon words. Total: {y5['meta']['count']}")

# --- Step 2: Strip the embedded corpus-data block from index.html ---
html = pathlib.Path('index.html').read_text(encoding='utf-8')

before = len(html)
# The block is one very long line; remove it (and its trailing newline)
html = re.sub(r'\r?\n<script id="corpus-data"[^\n]+</script>', '', html)
print(f"Corpus-data block removed: {before - len(html)} chars stripped")

pathlib.Path('index.html').write_text(html, encoding='utf-8')
print("index.html written.")
