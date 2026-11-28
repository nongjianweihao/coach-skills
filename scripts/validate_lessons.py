"""Validate normalized, single-account lesson arithmetic; not a source authenticity check."""
import json, sys
from decimal import Decimal, InvalidOperation
from datetime import date

def number(v):
    if not isinstance(v, str):
        raise ValueError('amount must be a decimal string')
    try:
        n = Decimal(v)
    except InvalidOperation as e:
        raise ValueError('invalid amount') from e
    if not n.is_finite():
        raise ValueError('nonfinite amount')
    return n

def validate(d):
    opening, reported = number(d['opening_balance']), number(d['reported_balance'])
    if opening < 0 or reported < 0:
        raise ValueError('negative balance outside this validator contract')
    entries = d['entries']
    if not isinstance(entries, list):
        raise ValueError('entries must be a list')
    seen, consumed, reversed_amount = set(), {}, {}
    balance = opening
    for e in entries:
        eid, kind = e['id'], e['kind']
        if not isinstance(eid, str) or not eid.strip() or eid in seen:
            raise ValueError('missing or duplicate entry id')
        seen.add(eid)
        n = number(e['delta'])
        dt = e['service_date']
        if dt is not None and (not isinstance(dt, str) or date.fromisoformat(dt).isoformat() != dt):
            raise ValueError('invalid service date')
        historical = kind in ('historical_consume', 'pending', 'absent')
        if type(e['affects_balance']) is not bool or e['affects_balance'] == historical:
            raise ValueError('incorrect balance effect')
        if kind in ('purchase', 'bonus', 'reversal') and n <= 0:
            raise ValueError('expected positive delta')
        if kind in ('consume', 'refund', 'historical_consume') and n >= 0:
            raise ValueError('expected negative delta')
        if kind in ('pending','absent') and n != 0:
            raise ValueError('pending or absent must be zero')
        if kind == 'adjustment' and (not isinstance(e.get('reason'), str) or not e['reason'].strip()):
            raise ValueError('adjustment needs reason')
        if kind not in ('purchase','bonus','consume','refund','reversal','adjustment','historical_consume','pending','absent'):
            raise ValueError('unknown event kind')
        if kind == 'consume':
            consumed[eid] = -n
        if kind == 'reversal':
            ref = e.get('reverses_id')
            if ref not in consumed or reversed_amount.get(ref, Decimal(0)) + n > consumed[ref]:
                raise ValueError('unmatched or excessive reversal')
            reversed_amount[ref] = reversed_amount.get(ref, Decimal(0)) + n
        if e['affects_balance']:
            balance += n
    if balance != reported:
        raise ValueError(f'balance mismatch: computed {balance}, reported {reported}')
    return {'status':'ARITHMETIC_PASS','computed_balance':str(balance),'entry_count':len(entries), 'unknown_service_dates':sum(e['kind'] in ('consume','historical_consume','pending','absent') and e['service_date'] is None for e in entries), 'scope':'normalized arithmetic only; verify source, completeness and dates separately'}

if __name__ == '__main__':
    try:
        with open(sys.argv[1], encoding='utf-8') as f:
            print(json.dumps(validate(json.load(f)), ensure_ascii=False))
    except (ValueError, KeyError, TypeError, IndexError, OSError) as e:
        print(json.dumps({'status':'REVIEW_REQUIRED','reason':str(e)}, ensure_ascii=False))
        sys.exit(1)
