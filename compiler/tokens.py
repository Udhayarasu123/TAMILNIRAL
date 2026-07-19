from enum import Enum, auto


class TokenType(Enum):
    # Keywords & Identifiers
    KEYWORD = auto()
    IDENTIFIER = auto()

    # Literals
    NUMBER = auto()
    STRING = auto()

    # Arithmetic Operators
    PLUS = auto()
    MINUS = auto()
    STAR = auto()
    SLASH = auto()

    # Assignment
    EQUAL = auto()

    # Parentheses
    LPAREN = auto()
    RPAREN = auto()

    # Special Tokens
    NEWLINE = auto()
    EOF = auto()


class Token:
    def __init__(self, token_type: TokenType, value):
        self.type = token_type
        self.value = value

    def __repr__(self):
        return f"{self.type.name}({self.value})"