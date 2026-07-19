from enum import Enum, auto


class TokenType(Enum):

    KEYWORD = auto()
    IDENTIFIER = auto()
    NUMBER = auto()
    STRING = auto()

    PLUS = auto()
    MINUS = auto()
    STAR = auto()
    SLASH = auto()

    EQUAL = auto()

    LPAREN = auto()
    RPAREN = auto()

    EOF = auto()


class Token:

    def __init__(self, token_type, value):
        self.type = token_type
        self.value = value

    def __repr__(self):
        return f"{self.type.name}({self.value})"