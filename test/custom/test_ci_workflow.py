# coding: utf-8

"""
The GitHub workflow runs on a fixed Ubuntu version, and regeneration leaves it alone
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ".github/workflows/python.yml"


class TestCiWorkflow(unittest.TestCase):
    """.github/workflows/python.yml and .openapi-generator-ignore"""

    def test_workflow_runs_on_a_fixed_ubuntu_version(self):
        text = (ROOT / WORKFLOW).read_text(encoding="utf-8")
        images = re.findall(r"^\s*runs-on:\s*(\S+)\s*$", text, re.MULTILINE)
        self.assertTrue(images, "%s names no runs-on" % WORKFLOW)
        for image in images:
            self.assertRegex(image, r"^ubuntu-\d+\.\d+$")

    def test_ignore_list_protects_the_workflow(self):
        lines = (ROOT / ".openapi-generator-ignore").read_text(encoding="utf-8").splitlines()
        self.assertIn(WORKFLOW, [line.strip() for line in lines])


if __name__ == '__main__':
    unittest.main()
