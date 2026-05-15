from pathlib import Path
from src.cleaner import build_inventory

def test_inventory():
    root = Path(__file__).parents[1] / 'test_directory'
    out = Path(__file__).parent / 'out.csv'
    build_inventory(root, out)
    text = out.read_text()
    assert 'filepath' in text and 'required' in text
    assert 'filename_v001.json' in text
