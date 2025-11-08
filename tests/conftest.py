import sys
import os

# Ensure project root is importable when running tests from the tests/ directory
ROOT = os.path.dirname(os.path.dirname(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
