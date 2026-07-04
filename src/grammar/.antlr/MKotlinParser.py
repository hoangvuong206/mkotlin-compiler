# Generated from /Users/hoangvuong/mkotlin-compiler/src/grammar/MKotlin.g4 by ANTLR 4.13.1
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,54,5,2,0,7,0,1,0,1,0,1,0,0,0,1,0,0,0,3,0,2,1,0,0,0,2,3,5,0,0,
        1,3,1,1,0,0,0,0
    ]

class MKotlinParser ( Parser ):

    grammarFileName = "MKotlin.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'break'", "'class'", "'continue'", "'data'", 
                     "'else'", "'false'", "'for'", "'fun'", "'if'", "'in'", 
                     "'is'", "'return'", "'true'", "'val'", "'var'", "'when'", 
                     "'while'", "'Int'", "'Float'", "'Boolean'", "'String'", 
                     "'Unit'", "<INVALID>", "'..'", "'++'", "'--'", "'=='", 
                     "'!='", "'<='", "'>='", "'||'", "'&&'", "'='", "'<'", 
                     "'>'", "'+'", "'-'", "'*'", "'/'", "'%'", "'!'", "'.'", 
                     "'{'", "'}'", "'('", "')'", "';'", "','", "':'", "'->'" ]

    symbolicNames = [ "<INVALID>", "BREAK", "CLASS", "CONTINUE", "DATA", 
                      "ELSE", "FALSE", "FOR", "FUN", "IF", "IN", "IS", "RETURN", 
                      "TRUE", "VAL", "VAR", "WHEN", "WHILE", "INTTYPE", 
                      "FLOATTYPE", "BOOLEANTYPE", "STRINGTYPE", "UNITTYPE", 
                      "IDENT", "RANGE", "INCREMENT", "DECREMENT", "EQ", 
                      "NEQ", "LE", "GE", "OR", "AND", "ASSIGN", "LT", "GT", 
                      "PLUS", "MINUS", "MUL", "DIV", "MOD", "NOT", "DOT", 
                      "LBRACE", "RBRACE", "LPAREN", "RPAREN", "SEMI", "COMMA", 
                      "COLON", "ARROW", "WS", "ERROR_CHAR", "ILLEGAL_ESCAPE", 
                      "UNCLOSE_STRING" ]

    RULE_program = 0

    ruleNames =  [ "program" ]

    EOF = Token.EOF
    BREAK=1
    CLASS=2
    CONTINUE=3
    DATA=4
    ELSE=5
    FALSE=6
    FOR=7
    FUN=8
    IF=9
    IN=10
    IS=11
    RETURN=12
    TRUE=13
    VAL=14
    VAR=15
    WHEN=16
    WHILE=17
    INTTYPE=18
    FLOATTYPE=19
    BOOLEANTYPE=20
    STRINGTYPE=21
    UNITTYPE=22
    IDENT=23
    RANGE=24
    INCREMENT=25
    DECREMENT=26
    EQ=27
    NEQ=28
    LE=29
    GE=30
    OR=31
    AND=32
    ASSIGN=33
    LT=34
    GT=35
    PLUS=36
    MINUS=37
    MUL=38
    DIV=39
    MOD=40
    NOT=41
    DOT=42
    LBRACE=43
    RBRACE=44
    LPAREN=45
    RPAREN=46
    SEMI=47
    COMMA=48
    COLON=49
    ARROW=50
    WS=51
    ERROR_CHAR=52
    ILLEGAL_ESCAPE=53
    UNCLOSE_STRING=54

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.1")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(MKotlinParser.EOF, 0)

        def getRuleIndex(self):
            return MKotlinParser.RULE_program




    def program(self):

        localctx = MKotlinParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 2
            self.match(MKotlinParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





