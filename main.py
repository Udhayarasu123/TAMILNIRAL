from compiler.lexer import Lexer

with open("examples/hello.tn", encoding="utf-8") as f:
    code = f.read()

lexer = Lexer(code)

tokens = lexer.tokenize()

for token in tokens:
    print(token)