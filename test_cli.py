"""Exercise the CLI against a working example."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CommandTest(unittest.TestCase):
    def test_example(self):
        files = {'catalog.json': '[{"sku":"A","price":3},{"sku":"B","stock":5}]\n'}
        cli = Path(__file__).resolve().with_name("cli.py")
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            for name, content in files.items():
                path = workspace / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content.encode("utf-8"))
            result = subprocess.run(
                [sys.executable, str(cli), *['catalog.json']],
                cwd=workspace,
                text=True,
                capture_output=True,
                check=False,
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, '{"sku": 2, "price": 1, "stock": 1}\n')


if __name__ == "__main__":
    unittest.main()
