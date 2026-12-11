#!/usr/bin/python3
"""This module defines a function that returns the dictionary of an object."""


def class_to_json(obj):
    """Return the dictionary description of obj for JSON serialization.

    Args:
        obj: an instance of a class with serializable attributes.
    """
    return obj.__dict__
