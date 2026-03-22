"""
conftest.py
Makes the project root available for pytest imports.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
