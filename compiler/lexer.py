from compiler.tokens import Token, TokenType


class Lexer:

    KEYWORDS = {
        "பதிப்பி"
    }

    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.current = self.text[0] if self.text else None

    def advance(self):
        self.pos += 1

        if self.pos < len(self.text):
            self.current = self.text[self.pos]
        else:
            self.current = None

    def skip_whitespace(self):
        while (
            self.current is not None
            and self.current in (" ", "\t", "\r")
        ):
            self.advance()

    def read_number(self):
        number = ""

        while (
            self.current is not None
            and self.current.isdigit()
        ):
            number += self.current
            self.advance()

        return Token(TokenType.NUMBER, int(number))

    def read_identifier(self):
        word = ""

        while (
            self.current is not None
            and (
                self.current.isalnum()
                or self.current == "_"
                or ord(self.current) >= 128
            )
        ):
            word += self.current
            self.advance()

        if word in self.KEYWORDS:
            return Token(TokenType.KEYWORD, word)

        return Token(TokenType.IDENTIFIER, word)

    def read_string(self):
        self.advance()  # Skip opening quote

        value = ""

        while (
            self.current is not None
            and self.current != '"'
        ):
            value += self.current
            self.advance()

        if self.current != '"':
            raise Exception("Unterminated string")

        self.advance()  # Skip closing quote

        return Token(TokenType.STRING, value)

    def tokenize(self):

        tokens = []

        while self.current is not None:

            if self.current in (" ", "\t", "\r"):
                self.skip_whitespace()
                continue

            if self.current == "\n":
                tokens.append(Token(TokenType.NEWLINE, "\\n"))
                self.advance()
                continue

            if self.current.isdigit():
                tokens.append(self.read_number())
                continue

            if self.current == '"':
                tokens.append(self.read_string())
                continue

            if (
                self.current.isalpha()
                or self.current == "_"
                or ord(self.current) >= 128
            ):
                tokens.append(self.read_identifier())
                continue

            if self.current == "+":
                tokens.append(Token(TokenType.PLUS, "+"))
                self.advance()
                continue

            if self.current == "-":
                tokens.append(Token(TokenType.MINUS, "-"))
                self.advance()
                continue

            if self.current == "*":
                tokens.append(Token(TokenType.STAR, "*"))
                self.advance()
                continue

            if self.current == "/":
                tokens.append(Token(TokenType.SLASH, "/"))
                self.advance()
                continue

            if self.current == "=":
                tokens.append(Token(TokenType.EQUAL, "="))
                self.advance()
                continue

            if self.current == "(":
                tokens.append(Token(TokenType.LPAREN, "("))
                self.advance()
                continue

            if self.current == ")":
                tokens.append(Token(TokenType.RPAREN, ")"))
                self.advance()
                continue

            raise Exception(
                f"Unexpected character '{self.current}'"
            )

        tokens.append(Token(TokenType.EOF, None))

        return tokens