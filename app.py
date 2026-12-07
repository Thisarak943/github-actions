"""A tiny command-line app for learning GitHub Actions."""

import os


def make_greeting(name: str) -> str:
    """Return a greeting for the supplied name."""
    cleaned_name = name.strip()
    if not cleaned_name:
        raise ValueError("name must not be empty")
    return f"Hello, {cleaned_name}!"


def main() -> None:
    app_name = os.getenv("APP_NAME", "GitHub Actions Demo")
    name = os.getenv("GREETING_NAME", "GitHub Actions")
    print(f"{app_name}: {make_greeting(name)}")


if __name__ == "__main__":
    main()
