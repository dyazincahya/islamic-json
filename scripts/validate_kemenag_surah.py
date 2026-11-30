"""Compare local surahs with an exact, cached snapshot of the Kemenag API.

Run without flags to inspect; --apply updates only after all 114 responses pass
validation. Snapshots, originals, and a detailed report are kept outside the repo.
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import tempfile
import time
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SURAH = ROOT / 'library/holy-quran/ministry-of-religion-of-the-republic-of-indonesia/surah'
HEADERS = {'Accept': 'application/json', 'Origin': 'https://quran.kemenag.go.id',
           'Referer': 'https://quran.kemenag.go.id/', 'User-Agent': 'Mozilla/5.0'}


def fetch(number, cache):
    path = cache / f'{number}.json'
    if path.exists():
        return json.loads(path.read_text(encoding='utf-8'))
    url = f'https://web-api.qurankemenag.net/quran-ayah?start=0&limit=300&surah={number}'
    for attempt in range(4):
        try:
            with urlopen(Request(url, headers=HEADERS), timeout=60) as response:
                raw = response.read()
            data = json.loads(raw)
            validate(number, data)
            path.write_bytes(raw)
            return data
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)


def validate(number, payload):
    rows = payload['data']
    assert rows, f'Empty surah {number}'
    meta = rows[0]['surah']
    assert meta['id'] == number
    assert len(rows) == meta['num_ayah'], f'Incomplete API response: {number}'
    assert [r['ayah'] for r in rows] == list(range(1, len(rows) + 1))
    for row in rows:
        assert row['surah_id'] == number and row['surah'] == meta
        for key in ('arabic', 'kitabah', 'latin', 'translation'):
            assert isinstance(row[key], str) and row[key], (number, row['ayah'], key)
    return rows, meta


def leaves(value, path=()):
    if isinstance(value, dict):
        for key, child in value.items():
            yield from leaves(child, path + (key,))
    else:
        yield path, value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--snapshot', type=Path)
    args = parser.parse_args()
    cache = args.snapshot or Path(tempfile.mkdtemp(prefix='kemenag-validation-'))
    cache.mkdir(parents=True, exist_ok=True)
    print(f'Snapshot: {cache}', flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        payloads = list(pool.map(lambda n: fetch(n, cache), range(1, 115)))
    validated = [validate(n, p) for n, p in enumerate(payloads, 1)]
    ids = [row['id'] for rows, _ in validated for row in rows]
    assert len(ids) == len(set(ids)) == 6236
    assert ids == list(range(1, 6237))
    changes, pending, hashes = [], [], {}
    for number, (rows, meta) in enumerate(validated, 1):
        path = SURAH / f'{number}.json'
        raw = path.read_bytes()
        original = json.loads(raw)
        updated = deepcopy(original)
        local = updated[str(number)]
        assert local['number'] == str(number)
        assert set(local['text']).issubset({str(r['ayah']) for r in rows})
        local['number_of_ayah'] = str(meta['num_ayah'])
        local['name'] = meta['arabic']
        local['name_latin'] = meta['transliteration']
        local['translations']['id']['name'] = meta['translation']
        # Preserve both API name variants and all additional API metadata.
        local['kemenag'] = {'surah': meta, 'ayah': {str(r['ayah']): r for r in rows}}
        for row in rows:
            key = str(row['ayah'])
            local['text'][key] = row['arabic']
            local['translations']['id']['text'][key] = row['translation']
        before = dict(leaves(original))
        after = dict(leaves(updated))
        assert before.keys() <= after.keys(), f'Data removed from {number}'
        for key, old in before.items():
            if after[key] != old:
                changes.append({'surah': number, 'path': list(key), 'before': old, 'after': after[key]})
        added = [list(k) for k in after.keys() - before.keys()]
        hashes[str(number)] = hashlib.sha256((cache / f'{number}.json').read_bytes()).hexdigest()
        pending.append((path, raw, updated, added))
    report = {'checked_at': datetime.now(timezone.utc).isoformat(), 'surahs': 114,
              'ayahs': len(ids), 'snapshot_sha256': hashes, 'changes': changes,
              'added_leaf_counts': {p.stem: len(a) for p, _, _, a in pending},
              'applied': args.apply}
    (cache / 'report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Changed existing fields:', dict(Counter('.'.join(c['path'][1:-1]) for c in changes)))
    if args.apply:
        backup = cache / 'originals'
        backup.mkdir(exist_ok=True)
        for path, raw, updated, _ in pending:
            saved = backup / path.name
            if not saved.exists():
                saved.write_bytes(raw)
            path.write_text(json.dumps(updated, ensure_ascii=False, indent=4) + '\n', encoding='utf-8', newline='\n')
        for path, _, expected, _ in pending:
            assert json.loads(path.read_text(encoding='utf-8')) == expected
        print('Applied and verified all 114 files; originals retained in snapshot.')
    print(f'Report: {cache / "report.json"}', flush=True)


if __name__ == '__main__':
    main()
