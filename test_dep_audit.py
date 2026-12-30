import unittest
from dep_audit import audit_dependencies

class TestDepAudit(unittest.TestCase):
    def test_catches_undeclared(self):
        src = chr(10).join(["import os", "from fastapi import FastAPI", "import nonexistent_pkg"])
        r = audit_dependencies(src, ["fastapi"])
        self.assertEqual(r["undeclared_imports"], ["nonexistent_pkg"])
        self.assertFalse(r["clean"])
    def test_stdlib_only_clean(self):
        r = audit_dependencies("import json, sys", [])
        self.assertTrue(r["clean"])

if __name__ == "__main__":
    unittest.main()
