import hashlib, pathlib, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent

class BuildTest(unittest.TestCase):
    def test_build_is_byte_exact_copy_of_site(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "dist"
            result = subprocess.run(
                [sys.executable, str(ROOT / "build.py"), "--out", str(out)],
                capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            built = sorted(p.relative_to(out).as_posix()
                           for p in out.rglob("*") if p.is_file())
            source = sorted(p.relative_to(ROOT / "site").as_posix()
                            for p in (ROOT / "site").rglob("*") if p.is_file())
            self.assertEqual(built, source)
            for rel in source:
                self.assertEqual(
                    hashlib.sha256((out / rel).read_bytes()).hexdigest(),
                    hashlib.sha256((ROOT / "site" / rel).read_bytes()).hexdigest(),
                    rel)
            self.assertIn("index.html", result.stdout)

if __name__ == "__main__":
    unittest.main()
