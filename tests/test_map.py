from pathlib import Path
import sqlite3
import unittest
from DIPOD.map_reader import read_node
DB=Path(__file__).resolve().parents[1]/'data/fieldmap.db'

class MapTests(unittest.TestCase):
    def test_core(self):self.assertEqual(len(read_node(DB)['nodes']),28)
    def test_unknown(self):self.assertEqual(read_node(DB,'missing')['status'],'UNKNOWN_NODE')
    def test_zero(self):self.assertEqual(read_node(DB,budget=0)['nodes'],[])
    def test_budget(self):self.assertEqual(read_node(DB,budget=3)['status'],'BUDGET_LIMIT')
    def test_negative(self):
        with self.assertRaises(ValueError):read_node(DB,budget=-1)
    def test_attribution(self):
        for e in read_node(DB)['evidence']:
            self.assertTrue(e['url'].startswith('https://stackoverflow.com/a/'))
            self.assertIn(e['license'],('CC BY-SA 3.0','CC BY-SA 4.0'))
    def test_no_private_tables(self):
        with sqlite3.connect(DB) as c:
            tables={r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            self.assertEqual(tables,{'nodes','edges','evidence','attribution','metadata'})

if __name__=='__main__':unittest.main()
