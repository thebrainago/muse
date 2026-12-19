import csv,unittest,re,datetime
rows=list(csv.DictReader(open('DATASET_v3.csv',encoding='utf-8')))
class T(unittest.TestCase):
    def test_rodden(self): self.assertTrue(all(r['rodden'] in ('AA','A') for r in rows))
    def test_time_url(self):
        for r in rows:
            self.assertRegex(r['gio_sinh_dong_ho'],r'^\d{2}:\d{2}$'); self.assertTrue(r['url_nguon_sinh'].startswith('http'))
            datetime.date.fromisoformat(r['ngay_sinh'])
    def test_unique(self):
        self.assertEqual(len({r['id'] for r in rows}),len(rows))
        self.assertEqual(len({(r['ten'].lower(),r['ngay_sinh']) for r in rows}),len(rows))
        q=[r['wikidata_qid'] for r in rows if r['wikidata_qid']]; self.assertEqual(len(set(q)),len(q))
    def test_labels(self):
        for r in rows: self.assertIn(r['giau_lon'],('','0','1'))
    def test_n(self): self.assertGreaterEqual(len(rows),250)
if __name__=='__main__': unittest.main()
