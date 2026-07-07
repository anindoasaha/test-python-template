from myproj.example import Greeting, greet


def test_greet_basic() -> None:
    result = greet("Ada")
    assert result == Greeting(recipient="Ada", message="Hello, Ada!")


def test_greet_blank_defaults_to_world() -> None:
    assert greet("   ").recipient == "world"
