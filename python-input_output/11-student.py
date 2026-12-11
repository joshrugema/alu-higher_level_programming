#!/usr/bin/python3
"""This module defines a class Student that can be saved and reloaded."""


class Student:
    """This class represents a student with a name and an age."""

    def __init__(self, first_name, last_name, age):
        """Create a new student.

        Args:
            first_name: the first name of the student.
            last_name: the last name of the student.
            age: the age of the student.
        """
        self.first_name = first_name
        self.last_name = last_name
        self.age = age

    def to_json(self, attrs=None):
        """Return the dictionary representation of the student.

        Args:
            attrs: a list of attribute names to keep. If it is not a list
                of strings, all the attributes are returned.
        """
        if type(attrs) is list and all(type(a) is str for a in attrs):
            new_dict = {}
            for key in attrs:
                if key in self.__dict__:
                    new_dict[key] = self.__dict__[key]
            return new_dict
        return self.__dict__

    def reload_from_json(self, json):
        """Replace all the attributes of the student with those in json.

        Args:
            json: a dictionary of attribute names and their new values.
        """
        for key in json:
            setattr(self, key, json[key])
