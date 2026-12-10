"""Rebuild the frozen, historically deduplicated OpenML 13 version 1 package.

Source: https://openml.org/data/v1/download/13/breast-cancer.arff
Original dataset: https://doi.org/10.24432/C51P4M (Zwitter and Soklic, 1988).
Source snapshot retrieved 2026-12-10; attribution terms: CC BY 4.0 at UCI.
No network access or live refresh: preserve this package's 272 distinct patterns.
"""
import csv
import hashlib
import io
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'archive/breast-cancer-openml-13-v1.arff'
COLUMNS = ['age','menopause','tumor-size','inv-nodes','node-caps','deg-malig','breast','breast-quad','irradiat','class']
SOURCE_SHA256 = '00d7a136d08c36f1c1386b2deda0485c85a4e80825b7166a039e410ea4660464'


def convert_row(row):
    """Convert exact yes/no values only in node-caps and irradiat."""
    if len(row) != len(COLUMNS):
        raise ValueError('Unexpected source row width')
    output = ['' if value == '?' else value for value in row]
    for index in (4, 8):
        if output[index] not in ('yes', 'no', ''):
            raise ValueError('Unexpected binary value')
        output[index] = {'yes':'true', 'no':'false', '':''}[output[index]]
    return output


def build_rows(source):
    declarations, lines = [], []
    in_data = False
    for line in source.splitlines():
        line = line.strip()
        if not line or line.startswith('%'):
            continue
        if in_data:
            lines.append(line)
        elif line.lower() == '@data':
            in_data = True
        elif line.lower().startswith('@attribute'):
            match = re.match(r"@attribute\s+(?:'([^']+)'|([^\s]+))", line, re.I)
            if not match:
                raise ValueError('Unexpected attribute declaration')
            declarations.append((match[1] or match[2]).lower())
    if declarations != COLUMNS or not in_data:
        raise ValueError('Unexpected source columns')
    raw_rows = list(csv.reader(lines, quotechar="'", strict=True))
    if len(raw_rows) != 286:
        raise ValueError('Frozen source must have 286 records')
    # Preserve the historical package's distinct-pattern edition, not source
    # record frequencies. Identical patterns may represent separate people.
    unique = list(dict.fromkeys(tuple(convert_row(row)) for row in raw_rows))
    if len(unique) != 272:
        raise ValueError('Expected 272 distinct source patterns')
    return unique


def main():
    raw = SOURCE.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SOURCE_SHA256:
        raise ValueError('Frozen source fingerprint mismatch')
    rows = build_rows(raw.decode('utf-8'))
    output = io.StringIO()
    writer = csv.writer(output, lineterminator='\n')
    writer.writerow(COLUMNS)
    writer.writerows(rows)
    (ROOT / 'data/breast-cancer.csv').write_text(output.getvalue())
    print('Built 272 distinct patterns from 286 frozen OpenML records; no network access.')


if __name__ == '__main__':
    main()
