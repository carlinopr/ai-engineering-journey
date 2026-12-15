"""Week 1 hello-world: proves the toolchain works."""

import platform
import sys
from datetime import date


def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to week 1 of the AI engineering roadmap."


def main() -> None:
    print(greet("World"))
    print(f"Python {platform.python_version()} at {sys.executable}")
    print(f"Today is {date.today():%A, %B %d, %Y}")


if __name__ == "__main__":
    main()
