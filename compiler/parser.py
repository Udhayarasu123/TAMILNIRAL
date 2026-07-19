from compiler.tokens import TokenType
from compiler.ast import (
    NumberNode,
    StringNode,
    VariableNode,
    BinaryNode,
    AssignNode,
    PrintNode,
)


class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.current = tokens[0]

    def advance(self):
        """Move to the next token."""
        if self.pos < len(self.tokens) - 1:
            self.pos += 1
            self.current = self.tokens[self.pos]

    def eat(self, token_type):
        """Consume the expected token."""
        if self.current.type == token_type:
            self.advance()
        else:
            raise Exception(
                f"Expected {token_type.name}, "
                f"but found {self.current.type.name}"
            )

    def program(self):
        """Parse an entire program."""

        statements = []

        while self.current.type != TokenType.EOF:

            if self.current.type == TokenType.NEWLINE:
                self.advance()
                continue

            statements.append(self.statement())

        return statements

    def statement(self):
        """Parse a single statement."""

        if (
            self.current.type == TokenType.KEYWORD
            and self.current.value == "பதிப்பி"
        ):
            return self.print_statement()

        if self.current.type == TokenType.IDENTIFIER:
            return self.assignment()

        raise Exception(f"Unknown statement: {self.current}")

    def assignment(self):
        """Parse variable assignment."""

        variable_name = self.current.value

        self.eat(TokenType.IDENTIFIER)
        self.eat(TokenType.EQUAL)

        expression = self.expression()

        return AssignNode(variable_name, expression)

    def print_statement(self):
        """Parse print statement."""

        self.eat(TokenType.KEYWORD)

        expression = self.expression()

        return PrintNode(expression)

    def expression(self):
        """
        expression :
            term (('+' | '-') term)*
        """

        node = self.term()

        while self.current.type in (
            TokenType.PLUS,
            TokenType.MINUS,
        ):

            operator = self.current.value

            if self.current.type == TokenType.PLUS:
                self.eat(TokenType.PLUS)
            else:
                self.eat(TokenType.MINUS)

            right = self.term()

            node = BinaryNode(node, operator, right)

        return node

    def term(self):
        """
        term :
            factor (('*' | '/') factor)*
        """

        node = self.factor()

        while self.current.type in (
            TokenType.STAR,
            TokenType.SLASH,
        ):

            operator = self.current.value

            if self.current.type == TokenType.STAR:
                self.eat(TokenType.STAR)
            else:
                self.eat(TokenType.SLASH)

            right = self.factor()

            node = BinaryNode(node, operator, right)

        return node

    def factor(self):
        """
        factor :
            NUMBER
            STRING
            IDENTIFIER
            '(' expression ')'
        """

        token = self.current

        if token.type == TokenType.NUMBER:
            self.eat(TokenType.NUMBER)
            return NumberNode(token.value)

        if token.type == TokenType.STRING:
            self.eat(TokenType.STRING)
            return StringNode(token.value)

        if token.type == TokenType.IDENTIFIER:
            self.eat(TokenType.IDENTIFIER)
            return VariableNode(token.value)

        if token.type == TokenType.LPAREN:
            self.eat(TokenType.LPAREN)

            node = self.expression()

            self.eat(TokenType.RPAREN)

            return node

        raise Exception(f"Unexpected token: {token}")