"""Utility script that offers a reusable greeting."""

from __future__ import annotations


def greeting(name: str = "World") -> str:
    """Return a friendly greeting for the given person."""
    return f"Hello, {name}!"


def main() -> None:
    """CLI entry point for the greeting script."""
    import argparse

    parser = argparse.ArgumentParser(description="Print a friendly greeting message.")
    parser.add_argument("-n", "--name", default="World", help="Name to greet")
    args = parser.parse_args()

    print(greeting(args.name))


if __name__ == "__main__":
    main()
