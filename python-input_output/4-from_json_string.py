#!/usr/bin/python3
"""This module defines a function that turns a JSON string into an object."""
import json


def from_json_string(my_str):
    """Return the Python object represented by a JSON string.

    Args:
        my_str: the JSON string to deserialize.
    """
    return json.loads(my_str)
