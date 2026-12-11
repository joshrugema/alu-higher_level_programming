#!/usr/bin/python3
"""This module defines a function that appends a string to a text file."""


def append_write(filename="", text=""):
    """Append text at the end of a UTF8 file and return the characters added.

    The file is created if it does not exist.

    Args:
        filename: the name of the file to append to.
        text: the string to add.
    """
    with open(filename, "a", encoding="utf-8") as f:
        return f.write(text)
