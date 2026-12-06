"""Greeting implementation for Sample 3."""


def greeting(name: str = "World") -> str:
    """Return a non-empty greeting containing the supplied name."""
    normalized_name = name.strip() or "World"
    return f"Hello, {normalized_name}!"
