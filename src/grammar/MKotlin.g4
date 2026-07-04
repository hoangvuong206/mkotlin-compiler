grammar MKotlin;

@lexer::header {
try:
    # Available when the lexer runs inside this project (e.g. the test suite).
    from src.grammar.lexererr import (
        ErrorToken,
        UncloseString,
        IllegalEscape,
    )
except ImportError:
    # Standalone fallback so the generated lexer has no dependency on this
    # project package layout (e.g. when a grader copies just the
    # generated files out of this project and runs them elsewhere).
    class LexerError(Exception):
        def __init__(self, message=""):
            super().__init__(message)
            self.message = message

    class ErrorToken(LexerError):
        def __init__(self, char):
            super().__init__(char)
            self.char = char

    class UncloseString(LexerError):
        def __init__(self, literal):
            super().__init__(literal)
            self.literal = literal

    class IllegalEscape(LexerError):
        def __init__(self, literal):
            super().__init__(literal)
            self.literal = literal
}

@lexer::members {
def emit(self):
    tk = self.type
    if tk == self.UNCLOSE_STRING:
        result = super().emit()
        raise UncloseString(result.text)
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit()
        raise IllegalEscape(result.text)
    elif tk == self.ERROR_CHAR:
        result = super().emit()
        raise ErrorToken(result.text)
    else:
        return super().emit()
}

options {
    language = Python3;
}

// ============================================================
//  Parser rules
// ============================================================
// See mkotlin_specification.md — Grammar Summary

program
    : sep* declList? sep* EOF
    ;

declList
    : decl (sep+ decl)*
    ;

decl
    : dataClassDecl
    | funcDecl
    ;

// ---------------- Data class declaration ----------------

dataClassDecl
    : DATA CLASS IDENT LPAREN memberList? RPAREN
    ;

memberList
    : member (COMMA member)*
    ;

member
    : IDENT COLON type
    ;

// ---------------- Function declaration ----------------

funcDecl
    : FUN IDENT LPAREN paramList? RPAREN (COLON type)? block
    ;

paramList
    : param (COMMA param)*
    ;

param
    : IDENT COLON type
    ;

type
    : INTTYPE
    | FLOATTYPE
    | BOOLEANTYPE
    | STRINGTYPE
    | UNITTYPE
    | IDENT
    ;

// ---------------- Separators ----------------
// sep = NEWLINE | ';'.  nlOpt marks the few spots where an optional
// NEWLINE is allowed before a <statement>/<block> continuation
// (see "Newlines and Layout" in the specification).

sep
    : NEWLINE
    | SEMI
    ;

nlOpt
    : NEWLINE*
    ;

// ---------------- Statements ----------------

block
    : LBRACE sep* stmtList? sep* RBRACE
    ;

stmtList
    : statement (sep+ statement)*
    ;

statement
    : varDeclStmt
    | ifStmt
    | whileStmt
    | forStmt
    | whenStmt
    | block
    | BREAK
    | CONTINUE
    | returnStmt
    | exprStmt
    ;

varDeclStmt
    : (VAL | VAR) IDENT (COLON type)? (ASSIGN expression)?
    ;

ifStmt
    : IF LPAREN expression RPAREN nlOpt statement (nlOpt ELSE nlOpt statement)?
    ;

whileStmt
    : WHILE LPAREN expression RPAREN nlOpt statement
    ;

forStmt
    : FOR LPAREN IDENT IN expression RPAREN nlOpt statement
    ;

whenStmt
    : WHEN (LPAREN expression RPAREN)? LBRACE sep* whenBranchList? sep* RBRACE
    ;

whenBranchList
    : whenBranch (sep* whenBranch)*
    ;

whenBranch
    : whenLabelList ARROW statement
    | ELSE ARROW statement
    ;

whenLabelList
    : expression (COMMA expression)*
    ;

returnStmt
    : RETURN expression?
    ;

exprStmt
    : expression
    ;

// ---------------- Expressions ----------------
// Precedence, lowest to highest:
//   assign(=) > || > && > ==/!= > </<=/>/>= > .. > +/- > */% >
//   unary(!,-,+,++,--) > postfix(./++/--/()) > primary

expression
    : assignExpr
    ;

assignExpr
    : orExpr (ASSIGN assignExpr)?
    ;

orExpr
    : andExpr (OR andExpr)*
    ;

andExpr
    : equalityExpr (AND equalityExpr)*
    ;

equalityExpr
    : relExpr ((EQ | NEQ) relExpr)*
    ;

relExpr
    : rangeExpr ((LT | LE | GT | GE) rangeExpr)*
    ;

rangeExpr
    : addExpr (RANGE addExpr)*
    ;

addExpr
    : mulExpr ((PLUS | MINUS) mulExpr)*
    ;

mulExpr
    : unaryExpr ((MUL | DIV | MOD) unaryExpr)*
    ;

unaryExpr
    : (PLUS | MINUS | NOT | INCREMENT | DECREMENT) unaryExpr
    | postfixExpr
    ;

postfixExpr
    : primary postfixOp*
    ;

postfixOp
    : DOT IDENT
    | INCREMENT
    | DECREMENT
    | LPAREN argList? RPAREN
    ;

argList
    : expression (COMMA expression)*
    ;

primary
    : LPAREN expression RPAREN
    | ifExpr
    | whenExpr
    | IDENT
    | INTLIT
    | FLOATLIT
    | STRINGLIT
    | TRUE
    | FALSE
    ;

ifExpr
    : IF LPAREN expression RPAREN expression ELSE expression
    ;

whenExpr
    : WHEN (LPAREN expression RPAREN)? LBRACE sep* whenExprBranchList sep* RBRACE
    ;

whenExprBranchList
    : whenExprBranch (sep* whenExprBranch)*
    ;

whenExprBranch
    : whenLabelList ARROW expression
    | ELSE ARROW expression
    ;

// ============================================================
//  Lexer rules
// ============================================================
// ==================== Keywords ====================

BREAK       : 'break' ;
CLASS       : 'class' ;
CONTINUE    : 'continue' ;
DATA        : 'data' ;
ELSE        : 'else' ;
FALSE       : 'false' ;
FOR         : 'for' ;
FUN         : 'fun' ;
IF          : 'if' ;
IN          : 'in' ;
IS          : 'is' ;
RETURN      : 'return' ;
TRUE        : 'true' ;
VAL         : 'val' ;
VAR         : 'var' ;
WHEN        : 'when' ;
WHILE       : 'while' ;

// ==================== Built-in Types ====================

INTTYPE        : 'Int' ;
FLOATTYPE      : 'Float' ;
BOOLEANTYPE    : 'Boolean' ;
STRINGTYPE     : 'String' ;
UNITTYPE       : 'Unit' ;

// ==================== Identifier ====================

IDENT
    : [a-zA-Z_] [a-zA-Z0-9_]*
    ;

// ==================== Operators ====================

RANGE      : '..' ;

INCREMENT  : '++' ;
DECREMENT  : '--' ;

EQ         : '==' ;
NEQ        : '!=' ;
LE         : '<=' ;
GE         : '>=' ;

OR         : '||' ;
AND        : '&&' ;

ASSIGN     : '=' ;

LT         : '<' ;
GT         : '>' ;

PLUS       : '+' ;
MINUS      : '-' ;
MUL        : '*' ;
DIV        : '/' ;
MOD        : '%' ;

NOT        : '!' ;

DOT        : '.' ;

// ==================== Separators ====================

LBRACE     : '{' ;
RBRACE     : '}' ;

LPAREN     : '(' ;
RPAREN     : ')' ;

SEMI       : ';' ;
COMMA      : ',' ;
COLON      : ':' ;

ARROW      : '->' ;

// ==================== Newline ====================
// NEWLINE is a real, non-skipped token (the parser decides where it
// may appear).  '\r' only survives here as an optional prefix of '\n'.

NEWLINE : '\r'? '\n' ;

// ==================== Comments ====================
// Block comments are not nested; an unclosed block comment at EOF is
// simply not matched by this rule (not one of the three lexical
// errors) and the lexer keeps tokenizing normally.

BLOCK_COMMENT : '/*' .*? '*/' -> skip ;
LINE_COMMENT  : '//' ~[\r\n]* -> skip ;

// ==================== Numeric literals ====================

fragment DIGIT    : [0-9] ;
fragment EXPONENT : [eE] [+-]? DIGIT+ ;
fragment FSUFFIX  : [fF] ;

// Integer literals may contain underscores between digits (not at the
// start/end, not doubled) — enforced by requiring a digit right after
// every underscore.
INTLIT
    : DIGIT (DIGIT | '_' DIGIT)*
    ;

// The trailing-dot alternative uses a semantic predicate so that the
// first dot of a RANGE ('..') is never swallowed into a float literal:
// '1..2' must lex as INTLIT(1) RANGE INTLIT(2), not FLOATLIT(1.) ...
FLOATLIT
    : DIGIT+ '.' {self._input.LA(1) != ord('.')}? DIGIT* EXPONENT? FSUFFIX?
    | '.' DIGIT+ EXPONENT? FSUFFIX?
    | DIGIT+ EXPONENT FSUFFIX?
    ;

// ==================== String literals ====================
// Error-detection order (first match wins): ILLEGAL_ESCAPE, then
// UNCLOSE_STRING, then a valid STRINGLIT.  The three rules below are
// structured so at most one of them can ever match a given input,
// which enforces that order without relying on rule declaration order.

fragment VALID_ESCAPE       : '\\' [bfrnt"\\$] ;
fragment ILLEGAL_ESCAPE_SEQ : '\\' ~[bfrnt"\\$] ;
fragment STR_CHAR           : ~["\\\r\n] ;

ILLEGAL_ESCAPE
    : '"' (VALID_ESCAPE | STR_CHAR)* ILLEGAL_ESCAPE_SEQ
      { self.text = self.text[1:] }
    ;

UNCLOSE_STRING
    : '"' (VALID_ESCAPE | STR_CHAR)* '\\'? ('\r' | '\n' | EOF)
      { self.text = self.text[1:-1] if self.text[-1] in ('\r', '\n') else self.text[1:] }
    ;

STRINGLIT
    : '"' (VALID_ESCAPE | STR_CHAR)* '"'
      { self.text = self.text[1:-1] }
    ;

// ==================== Whitespace & catch-all error ====================
// NEWLINE is intentionally NOT part of WS — it is a significant token.

WS : [ \t\f]+ -> skip ;

ERROR_CHAR : . ;
