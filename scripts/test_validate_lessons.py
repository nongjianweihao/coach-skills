import copy, json, unittest
from pathlib import Path
from validate_lessons import validate

class Tests(unittest.TestCase):
    def setUp(self):
        self.d = json.loads((Path(__file__).parent.parent/'examples/demo-lessons.json').read_text(encoding='utf-8'))
    def test_valid(self): self.assertEqual(validate(self.d)['computed_balance'],'3')
    def test_mismatch(self):
        self.d['reported_balance']='2'
        with self.assertRaises(ValueError): validate(self.d)
    def test_duplicate(self):
        self.d['entries'].append(copy.deepcopy(self.d['entries'][1]))
        with self.assertRaises(ValueError): validate(self.d)
    def test_historical_no_double_debit(self):
        self.d['entries'][0]['affects_balance']=True
        with self.assertRaises(ValueError): validate(self.d)
    def test_pending_no_debit(self):
        self.d['entries'][4]['delta']='-1'
        with self.assertRaises(ValueError): validate(self.d)
    def test_absent_no_debit(self):
        self.d['entries'][5]['affects_balance']=True
        with self.assertRaises(ValueError): validate(self.d)
    def test_over_reversal(self):
        self.d['entries'][3]['delta']='2'; self.d['reported_balance']='4'
        with self.assertRaises(ValueError): validate(self.d)
    def test_bad_date(self):
        self.d['entries'][1]['service_date']='2026-02-30'
        with self.assertRaises(ValueError): validate(self.d)
    def test_nonfinite(self):
        self.d['opening_balance']='NaN'
        with self.assertRaises(ValueError): validate(self.d)
    def test_unknown_date_disclosed(self):
        self.d['entries'][1]['service_date']=None
        self.assertEqual(validate(self.d)['unknown_service_dates'],1)
    def test_missing_reversal_target(self):
        self.d['entries'][3]['reverses_id']='not-here'
        with self.assertRaises(ValueError): validate(self.d)
    def test_adjustment_reason(self):
        self.d['entries'].append({'id':'adj','kind':'adjustment','delta':'1','affects_balance':True,'service_date':None})
        self.d['reported_balance']='4'
        with self.assertRaises(ValueError): validate(self.d)

if __name__=='__main__': unittest.main(verbosity=2)
