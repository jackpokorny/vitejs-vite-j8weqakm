"""Example module demonstrating Python best practices."""


def greet(name: str) -> str:
    """
    Generate a greeting message for the given name.

    Args:
        name: The name to greet.

    Returns:
        A greeting message string.
    """
    if not name:
        raise ValueError("Name cannot be empty")
    return f"Hello, {name}!"


def add_numbers(a: int, b: int) -> int:
    """
    Add two numbers together.

    Args:
        a: First number.
        b: Second number.

    Returns:
        The sum of a and b.
    """
    return a + b
