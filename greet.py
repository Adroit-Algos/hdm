#!/usr/bin/env python3
"""
A simple greeting program.
"""

def greet(name="World"):
    """
    Greet the user with a hello message.
    
    Args:
        name (str): The name to greet. Defaults to "World".
    
    Returns:
        str: A greeting message.
    """
    return f"Hello, {name}!"


def main():
    """Main function to run the greeting program."""
    print("hello")


if __name__ == "__main__":
    main()
