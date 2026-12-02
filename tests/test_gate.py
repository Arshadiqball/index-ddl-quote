import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "index-ddl-quote" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "index-ddl-quote" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_index_ddl_quote", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'page': 'create index invoices_customer_idx on invoices (customer_id)',
 'line': 'invoices_customer_idx',
 'anchor': 'invoices',
 'draft': 'Add some index on invoices.'}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("phrase" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
