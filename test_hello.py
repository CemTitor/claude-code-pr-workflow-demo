from hello import goodbye, greet, greet_many


def test_greet_single():
    assert greet("Ali") == "Hello, Ali!"


def test_greet_default_and_blank():
    assert greet() == "Hello, world!"
    assert greet("   ") == "Hello, world!"


def test_greet_many_includes_all_names():
    assert greet_many(["Ali", "Veli", "Ayse"]) == [
        "Hello, Ali!",
        "Hello, Veli!",
        "Hello, Ayse!",
    ]


def test_greet_many_empty():
    assert greet_many([]) == []


def test_goodbye():
    assert goodbye("Ali") == "Goodbye, Ali!"
    assert goodbye("") == "Goodbye, world!"
    assert goodbye("   ") == "Goodbye, world!"
