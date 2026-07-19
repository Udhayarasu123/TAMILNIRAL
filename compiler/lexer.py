from compiler.tokens import Token, TokenType

KEYWORDS = {
    "பதிப்பி"
}


class Lexer:

    def __init__(self, text):
        self.text = text
        self.pos = 0

        if len(text) > 0:
            self.current = text[0]
        else:
            self.current = None

    def advance(self):
        self.pos += 1

        if self.pos >= len(self.text):
            self.current = None
        else:
            self.current = self.text[self.pos]

    def skip_space(self):
        while self.current is not None and self.current.isspace():
            self.advance()

    def read_word(self):

        word = ""

        while (
            self.current is not None
            and (
                self.current.isalnum()
                or self.current == "_"
                or ord(self.current) > 127
            )
        ):

            word += self.current
            self.advance()

        return word

    def read_number(self):

        number = ""

        while self.current is not None and self.current.isdigit():
            number += self.current
            self.advance()

        return Token(TokenType.NUMBER, int(number))

    def read_string(self):

        self.advance()

        value = ""

        while self.current is not None and self.current != '"':

            value += self.current
            self.advance()

        self.advance()

        return Token(TokenType.STRING, value)

    def tokenize(self):

        tokens = []

        while self.current is not None:

            if self.current.isspace():
                self.skip_space()
                continue

            if self.current == '"':
                tokens.append(self.read_string())
                continue

            if self.current.isdigit():
                tokens.append(self.read_number())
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

            if (
                self.current.isalpha()
                or self.current == "_"
                or ord(self.current) > 127
            ):

                word = self.read_word()

                if word in KEYWORDS:
                    tokens.append(Token(TokenType.KEYWORD, word))
                else:
                    tokens.append(Token(TokenType.IDENTIFIER, word))

                continue

            print("Unknown Character:", self.current)
            self.advance()

        tokens.append(Token(TokenType.EOF, ""))

        return tokens