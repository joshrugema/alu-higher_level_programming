#!/usr/bin/python3
"""This module defines a function that prints the content of a text file."""


def read_file(filename=""):
    """Read a UTF8 text file and print its content to stdout.

    Args:
        filename: the name of the file to read.
    """
    with open(filename, encoding="utf-8") as f:
        print(f.read(), end="")
