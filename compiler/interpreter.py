from compiler.ast import (
    NumberNode,
    StringNode,
    VariableNode,
    BinaryNode,
    AssignNode,
    PrintNode,
)


class Interpreter:

    def __init__(self):
        self.variables = {}

    def execute(self, program):
        for statement in program:
            self.visit(statement)

    def visit(self, node):

        if isinstance(node, AssignNode):
            return self.visit_assign(node)

        if isinstance(node, PrintNode):
            return self.visit_print(node)

        raise Exception(f"Unknown node: {type(node).__name__}")

    def visit_assign(self, node):
        value = self.evaluate(node.expression)
        self.variables[node.name] = value

    def visit_print(self, node):
        value = self.evaluate(node.expression)
        print(value)

    def evaluate(self, node):

        if isinstance(node, NumberNode):
            return node.value

        if isinstance(node, StringNode):
            return node.value

        if isinstance(node, VariableNode):

            if node.name not in self.variables:
                raise Exception(
                    f"Undefined variable '{node.name}'"
                )

            return self.variables[node.name]

        if isinstance(node, BinaryNode):

            left = self.evaluate(node.left)
            right = self.evaluate(node.right)

            if node.operator == "+":
                return left + right

            if node.operator == "-":
                return left - right

            if node.operator == "*":
                return left * right

            if node.operator == "/":
                return left / right

            raise Exception(
                f"Unknown operator '{node.operator}'"
            )

        raise Exception(
            f"Cannot evaluate {type(node).__name__}"
        )