import importlib.util, shutil, sys, tempfile, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
spec = importlib.util.spec_from_file_location("validator", ROOT/"manhphai_validator.py")
validator = importlib.util.module_from_spec(spec); spec.loader.exec_module(validator)

class TestPrereg(unittest.TestCase):
    def test_tamper_refused(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td); (root/"code").mkdir()
            shutil.copy(ROOT/"LUAT_15.md", root/"LUAT_15.md")
            shutil.copy(ROOT/"code"/"laws.py", root/"code"/"laws.py")
            validator.register(root)
            validator.verify_registration(root)          # khớp: không lỗi
            (root/"LUAT_15.md").write_text(
                (root/"LUAT_15.md").read_text(encoding="utf-8")+"\nSửa sau đăng ký.\n",
                encoding="utf-8")
            with self.assertRaises(SystemExit):
                validator.verify_registration(root)
    def test_split_deterministic_stratified(self):
        rows = validator.simulate(n=100)
        cols = list(validator.OUTCOME_BASE_RATES)
        a = validator.stratified_split(rows, cols)
        b = validator.stratified_split(rows, cols)
        self.assertEqual(a,b)
        self.assertTrue(0 < sum(v=="test" for v in a.values()) < 100)
if __name__ == "__main__":
    unittest.main()
