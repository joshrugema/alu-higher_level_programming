#!/usr/bin/python3
"""This module defines a function that turns an object into a JSON string."""
import json


def to_json_string(my_obj):
    """Return the JSON representation (a string) of an object.

    Args:
        my_obj: the object to serialize.
    """
    return json.dumps(my_obj)
