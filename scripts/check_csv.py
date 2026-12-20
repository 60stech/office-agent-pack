#!/usr/bin/env python3
"""Read-only CSV checker: empty fields, duplicate emails, anomalous amounts."""
import csv, sys
from collections import Counter
path=sys.argv[1] if len(sys.argv)>1 else 'examples/fake-data.csv'
with open(path,encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
emails=Counter(r.get('email','') for r in rows if r.get('email'))
for i,r in enumerate(rows,2):
    for k,v in r.items():
        if v=='': print(f'Row {i}: empty field {k}')
    if r.get('email') and emails[r['email']]>1: print(f"Row {i}: duplicate email {r['email']}")
    if 'amount' in r:
        try:
            if float(r['amount'])<=0: print(f'Row {i}: anomalous amount')
        except ValueError: print(f'Row {i}: non-numeric amount')
print(f'Checked {len(rows)} rows, no files modified.')
