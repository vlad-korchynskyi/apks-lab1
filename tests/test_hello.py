import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

from hello import add, greeting


def test_BasicAddition():
    assert add(2, 3) == 5


def test_Greeting():
    assert greeting() == "Hello, World!"
