import csv
import io
import re
from decimal import Decimal
from typing import Dict, List, NamedTuple, Optional
from .load import InputError


class Draw(NamedTuple):
    header: List[str]
    rows: Dict[int, Dict[str, str]]
    release: Optional[Dict[str, str]]


def money(text: str) -> Optional[Decimal]:
    text = text.strip()
    if not re.fullmatch(r'\A\$?(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]{1,2})?\Z', text):
        return None
    return Decimal(text.replace('$', '').replace(',', ''))


def parse_csv(text: str) -> Draw:
    def records():
        try:
            yield from csv.reader(io.StringIO(text, newline=''), strict=True)
        except csv.Error:
            raise InputError('not valid CSV')

    reader = records()
    header = next(reader, None)
    if not header:
        raise InputError('input is empty')
    if len(set(header)) != len(header):
        raise InputError('duplicate column')
    for name in ('line', 'item', 'estimate', 'pct_complete', 'previous', 'request', 'draw_number'):
        if name not in header:
            raise InputError('missing column ' + name)
    rows: Dict[int, Dict[str, str]] = {}
    release: Optional[Dict[str, str]] = None
    for fields in reader:
        if release is None and not fields:
            release = {}
            continue
        if release is not None:
            if len(fields) != 2 or fields[0] not in ('total_this_draw', 'holdback', 'net_due') or fields[0] in release:
                raise InputError('bad release section')
            release[fields[0]] = fields[1]
            continue
        if len(fields) != len(header):
            raise InputError('row has the wrong number of fields')
        row = dict(zip(header, fields))
        if not re.fullmatch(r'\A(?:[1-9]|[12][0-9]|3[0-6])\Z', row['line']):
            raise InputError('line numbers must be whole numbers 1 to 36')
        number = int(row['line'])
        if number in rows:
            raise InputError('duplicate line number')
        rows[number] = row
    if release is not None and len(release) != 3:
        raise InputError('release section needs total_this_draw, holdback and net_due')
    return Draw(header, rows, release)
