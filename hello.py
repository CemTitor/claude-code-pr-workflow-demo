import sys


def _clean(name: str) -> str:
    return name.strip() or "world"


def greet(name: str = "world") -> str:
    return f"Hello, {_clean(name)}!"


def goodbye(name: str = "world") -> str:
    return f"Goodbye, {_clean(name)}!"


def greet_many(names: list[str]) -> list[str]:
    return [greet(n) for n in names]


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) > 1:
        print("\n".join(greet_many(args)))
    else:
        print(greet(args[0]) if args else greet())
