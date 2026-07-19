# TamilNiral Grammar v0.1

statement
    : print_statement
    | assignment

print_statement
    : 'பதிப்பி' expression

assignment
    : IDENTIFIER '=' expression

expression
    : term (('+'|'-') term)*

term
    : factor (('*'|'/') factor)*

factor
    : NUMBER
    | STRING
    | IDENTIFIER
    | '(' expression ')'