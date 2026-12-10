from enum import Enum


class Region(Enum):
    CHINA = "cn"

    @classmethod
    def get_value_from_string(cls, string):
        return cls(string)
