from compiler.lexer import Lexer
from compiler.parser import Parser
from compiler.interpreter import Interpreter

source = """
அ = 100
ஆ = 200

பதிப்பி அ + ஆ
""".strip()

lexer = Lexer(source)
tokens = lexer.tokenize()

parser = Parser(tokens)
program = parser.program()

interpreter = Interpreter()
interpreter.execute(program)