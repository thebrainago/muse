import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from code.stats import (apply_gate, benjamini_hochberg,
    bootstrap_precision_ci, cohens_h, evaluate_law, fisher_exact_greater,
    odds_ratio_ci, wilson_interval)

class TestStats(unittest.TestCase):
    def test_bh_hand_example(self):
        # p=[.01,.04,.03], m=3 -> q=[.03,.04,.04] (tính tay)
        q = benjamini_hochberg([0.01,0.04,0.03])
        for got,exp in zip(q,[0.03,0.04,0.04]): self.assertAlmostEqual(got,exp,places=9)
    def test_fisher_known(self):
        # [[3,1],[1,3]] greater = 17/70
        self.assertAlmostEqual(fisher_exact_greater(3,1,1,3), 17/70, places=9)
        self.assertAlmostEqual(fisher_exact_greater(0,5,5,5), 1.0, places=9)
    def test_wilson_known(self):
        lo,hi = wilson_interval(50,100)
        self.assertAlmostEqual(lo,0.4038,delta=0.001)
        self.assertAlmostEqual(hi,0.5962,delta=0.001)
    def test_bootstrap_reproducible_seed(self):
        fired=[1]*40+[0]*60; y=[1]*30+[0]*10+[1]*20+[0]*40
        a=bootstrap_precision_ci(fired,y,n_boot=500,seed=42)
        b=bootstrap_precision_ci(fired,y,n_boot=500,seed=42)
        self.assertEqual(a,b); self.assertLess(a[0],0.75); self.assertGreater(a[1],0.75)
    def test_odds_ratio_and_cohens_h(self):
        or_,lo,hi = odds_ratio_ci(30,10,20,40)
        self.assertAlmostEqual(or_,6.0,places=9); self.assertLess(lo,6.0); self.assertGreater(hi,6.0)
        self.assertAlmostEqual(cohens_h(0.5,0.5),0.0,places=9)
        self.assertGreater(cohens_h(0.8,0.3),0)
    def test_gate_planted_signal_passes(self):
        # Tín hiệu cấy CHỈ trong test: precision .9, coverage .5, nền .5
        fired=[1]*100+[0]*100; y=[1]*90+[0]*10+[1]*10+[0]*90
        s=evaluate_law(fired,y,seed=7,n_boot=500,n_perm=1000)
        s.q_bh=0.001; apply_gate(s)
        self.assertTrue(s.gate_pass, s.gate_detail)
        self.assertLess(s.fisher_p,0.001); self.assertLess(s.permutation_p,0.01)
    def test_gate_null_fails(self):
        fired=[1,0]*100; y=[1,1,0,0]*50
        s=evaluate_law(fired,y,seed=7,n_boot=500,n_perm=1000)
        s.q_bh=0.9; apply_gate(s)
        self.assertFalse(s.gate_pass)
if __name__ == "__main__":
    unittest.main()
