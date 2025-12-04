import os
import sys
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from app.text_processor import extract_keywords

texts = [
    "Dependency management is extremely important in real projects.",
    "Old libraries cause production issues."
]

print(extract_keywords(texts))
