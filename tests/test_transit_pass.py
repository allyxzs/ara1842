import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from transit_pass.core import analyze, chart_svg, demo_analysis
from transit_pass.web import PAGE

class Core(unittest.TestCase):
    def test_demo(self):
        a = demo_analysis()
        self.assertEqual(a["summary"]["rides_total"], "44")
        self.assertEqual(a["summary"]["pay_as_you_go"], "228.80")
        self.assertEqual(a["summary"]["breakeven_rides_per_pass"], "45")
        self.assertEqual(a["summary"]["verdict"], "single tickets")
    def test_pass_wins(self):
        a = analyze({"single_fare": 5, "pass_price": 100, "rides_per_week": 10, "weeks": 4})
        self.assertEqual(a["summary"]["verdict"], "pass")
        self.assertEqual(a["summary"]["savings_with_pass"], "100.00")
    def test_multi_pass_period(self):
        a = analyze({"single_fare": 5, "pass_price": 100, "rides_per_week": 10, "weeks": 9, "pass_days": 30})
        self.assertEqual(a["summary"]["pass_cost"], "300.00")  # ceil(63/30)=3 passes
    def test_rejects(self):
        for bad in [{}, {"single_fare": 0, "pass_price": 1, "rides_per_week": 1},
                    {"single_fare": 1, "pass_price": -1, "rides_per_week": 1}, "x"]:
            with self.assertRaises(ValueError):
                analyze(bad)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_analysis()), chart_svg(demo_analysis()))
    def test_trilingual(self):
        for l in ['"en":', '"pt":', '"es":']:
            self.assertIn(l, PAGE)
        for k in ["title", "sub", "hero", "note", "demo", "analyze", "input", "result", "summary", "footer"]:
            self.assertGreaterEqual(PAGE.count(f'"{k}":'), 3, k)
        self.assertIn("localStorage", PAGE)
        root = os.path.join(os.path.dirname(__file__), "..")
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(root, f), encoding="utf-8") as fh:
                s = fh.read()
            self.assertIn("README.pt-BR.md", s); self.assertIn("README.es.md", s); self.assertIn("demo.gif", s)

if __name__ == "__main__":
    unittest.main()
