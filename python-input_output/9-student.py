#!/usr/bin/python3
"""This module defines a class Student."""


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

    def to_json(self):
        """Return the dictionary representation of the student."""
        return self.__dict__
