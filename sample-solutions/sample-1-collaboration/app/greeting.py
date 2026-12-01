"""Greeting feature for Sample 1."""


def greeting(name: str = "World") -> str:
    """Return a friendly greeting for the supplied name."""
    normalized_name = name.strip() or "World"
    return f"Hello, {normalized_name}!"
