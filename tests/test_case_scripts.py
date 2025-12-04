import os
import sys
import math
from pathlib import Path

# Ensure project package importable
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from app.data_loader import load_csv, normalize_column
from app.text_processor import extract_keywords
from app.visualizer import plot_histogram


def test_case_1_normalize():
    # prepare CSV
    tmp = Path('tmp_case1.csv')
    rows = [{'value': i} for i in [1, 2, 3, 4, 5]]
    import csv
    with tmp.open('w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=['value'])
        w.writeheader()
        w.writerows(rows)

    data = load_csv(str(tmp))
    norm = normalize_column(data, 'value')
    assert len(norm) == 5
    # first three approximate expected
    assert math.isclose(norm[0], -1.41421356, rel_tol=1e-6)
    assert math.isclose(norm[1], -0.70710678, rel_tol=1e-6)
    assert math.isclose(norm[2], 0.0, rel_tol=1e-6)

    tmp.unlink()


def test_case_2_extract_keywords():
    texts = [
        "Dependency management is extremely important in real projects.",
        "Old libraries cause production issues."
    ]
    res = extract_keywords(texts)
    assert isinstance(res, list) and len(res) == 2
    # ensure some expected keywords are present
    assert 'Dependency' in res[0]
    assert 'management' in res[0]
    assert 'libraries' in res[1]
    assert 'production' in res[1]


def test_case_3_visualizer_and_xml(tmp_path):
    # histogram
    plt = plot_histogram([1,2,3,4,5], title='Test Plot')
    out = tmp_path / 'plot.png'
    plt.savefig(str(out))
    assert out.exists()
    # xml parsing
    import xml.etree.ElementTree as ET
    xml_content = "<root><item>123</item></root>"
    root = ET.fromstring(xml_content)
    assert root[0].text == '123'
