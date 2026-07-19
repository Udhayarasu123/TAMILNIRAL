from compiler.tokens import *


KEYWORDS = [
    "பதிப்பி"
]


class Lexer:

    def __init__(self, text):

        self.text = text

        self.pos = 0

        self.tokens = []

    def tokenize(self):

        words = self.text.split()

        for word in words:

            if word in KEYWORDS:

                self.tokens.append(
                    Token(TokenType.KEYWORD, word)
                )

            elif word.isdigit():

                self.tokens.append(
                    Token(TokenType.NUMBER, int(word))
                )

            elif word.startswith('"') and word.endswith('"'):

                self.tokens.append(
                    Token(TokenType.STRING, word[1:-1])
                )

            else:

                self.tokens.append(
                    Token(TokenType.IDENTIFIER, word)
                )

        self.tokens.append(Token(TokenType.EOF, ""))

        return self.tokens