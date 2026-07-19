from abc import ABC


class ASTNode(ABC):
    """Base class for all AST nodes."""
    pass


class NumberNode(ASTNode):
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"NumberNode({self.value})"


class StringNode(ASTNode):
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f'StringNode("{self.value}")'


class VariableNode(ASTNode):
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"VariableNode({self.name})"


class BinaryNode(ASTNode):
    """
    Represents binary expressions.

    Examples:
        10 + 20
        அ * ஆ
        அ > 10
        அ == ஆ
    """

    def __init__(self, left, operator, right):
        self.left = left
        self.operator = operator
        self.right = right

    def __repr__(self):
        return (
            f"BinaryNode("
            f"{self.left}, "
            f"'{self.operator}', "
            f"{self.right})"
        )


class AssignNode(ASTNode):
    """
    Represents variable assignment.

    Example:
        அ = 100
    """

    def __init__(self, name, expression):
        self.name = name
        self.expression = expression

    def __repr__(self):
        return (
            f"AssignNode("
            f"{self.name}, "
            f"{self.expression})"
        )


class PrintNode(ASTNode):
    """
    Represents the 'பதிப்பி' statement.
    """

    def __init__(self, expression):
        self.expression = expression

    def __repr__(self):
        return f"PrintNode({self.expression})"