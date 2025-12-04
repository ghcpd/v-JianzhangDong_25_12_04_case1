import os
import sys
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from app.visualizer import plot_histogram
import xml.etree.ElementTree as ET

# Test matplotlib functionality (stubbed when matplotlib not available)
plt = plot_histogram([1, 2, 3, 4, 5], title="Test Plot")
# savefig should exist on plt (either real matplotlib or stub)
plt.savefig("plot.png")

# Test XML parsing using stdlib
xml_content = "<root><item>123</item></root>"
root = ET.fromstring(xml_content)
print("XML Parsed:", root[0].text)
