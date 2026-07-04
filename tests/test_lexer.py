"""
Lexer test cases for MKotlin compiler.
"""

from tests.utils import Tokenizer


# ========== Simple Test Cases (10 types) ==========
def test_keyword_val():
    """1. Keyword"""
    assert Tokenizer.tokens("val") == "val,EOF"


def test_operator_eq():
    """2. Operator"""
    assert Tokenizer.tokens("==") == "==,EOF"


def test_separator_semi():
    """3. Separator"""
    assert Tokenizer.tokens(";") == ";,EOF"


def test_integer_with_underscores():
    """4. Integer literal"""
    assert Tokenizer.tokens("1_000") == "1_000,EOF"


def test_float_literal():
    """5. Float literal"""
    assert Tokenizer.tokens("3.14") == "3.14,EOF"


def test_string_simple():
    """6. String literal"""
    assert Tokenizer.tokens('"hello"') == "hello,EOF"


def test_identifier_simple():
    """7. Identifier"""
    assert Tokenizer.tokens("foo") == "foo,EOF"


def test_line_comment():
    """8. Line comment"""
    assert Tokenizer.tokens("val x // comment") == "val,x,EOF"


def test_mixed_expression():
    """9. Mixed: operators and literals"""
    assert Tokenizer.tokens("1 + 2") == "1,+,2,EOF"


def test_unrecognized_char():
    """10. Lexical error"""
    assert Tokenizer.tokens("@") == "@"


# ========== Keywords (11-26) ==========
def test_keyword_break():
    """11. Keyword: break"""
    assert Tokenizer.tokens("break") == "break,EOF"


def test_keyword_class():
    """12. Keyword: class"""
    assert Tokenizer.tokens("class") == "class,EOF"


def test_keyword_continue():
    """13. Keyword: continue"""
    assert Tokenizer.tokens("continue") == "continue,EOF"


def test_keyword_data():
    """14. Keyword: data"""
    assert Tokenizer.tokens("data") == "data,EOF"


def test_keyword_else():
    """15. Keyword: else"""
    assert Tokenizer.tokens("else") == "else,EOF"


def test_keyword_false():
    """16. Keyword/boolean literal: false"""
    assert Tokenizer.tokens("false") == "false,EOF"


def test_keyword_for():
    """17. Keyword: for"""
    assert Tokenizer.tokens("for") == "for,EOF"


def test_keyword_fun():
    """18. Keyword: fun"""
    assert Tokenizer.tokens("fun") == "fun,EOF"


def test_keyword_if():
    """19. Keyword: if"""
    assert Tokenizer.tokens("if") == "if,EOF"


def test_keyword_in():
    """20. Keyword: in"""
    assert Tokenizer.tokens("in") == "in,EOF"


def test_keyword_is():
    """21. Keyword: is"""
    assert Tokenizer.tokens("is") == "is,EOF"


def test_keyword_return():
    """22. Keyword: return"""
    assert Tokenizer.tokens("return") == "return,EOF"


def test_keyword_true():
    """23. Keyword/boolean literal: true"""
    assert Tokenizer.tokens("true") == "true,EOF"


def test_keyword_var():
    """24. Keyword: var"""
    assert Tokenizer.tokens("var") == "var,EOF"


def test_keyword_when():
    """25. Keyword: when"""
    assert Tokenizer.tokens("when") == "when,EOF"


def test_keyword_while():
    """26. Keyword: while"""
    assert Tokenizer.tokens("while") == "while,EOF"


# ========== Built-in types (27-31) ==========
def test_type_int():
    """27. Built-in type: Int"""
    assert Tokenizer.tokens("Int") == "Int,EOF"


def test_type_float():
    """28. Built-in type: Float"""
    assert Tokenizer.tokens("Float") == "Float,EOF"


def test_type_boolean():
    """29. Built-in type: Boolean"""
    assert Tokenizer.tokens("Boolean") == "Boolean,EOF"


def test_type_string():
    """30. Built-in type: String"""
    assert Tokenizer.tokens("String") == "String,EOF"


def test_type_unit():
    """31. Built-in type: Unit"""
    assert Tokenizer.tokens("Unit") == "Unit,EOF"


# ========== Identifiers (32-36) ==========
def test_identifier_underscore_only():
    """32. Identifier: single underscore"""
    assert Tokenizer.tokens("_") == "_,EOF"


def test_identifier_leading_underscore():
    """33. Identifier: leading underscore"""
    assert Tokenizer.tokens("_foo") == "_foo,EOF"


def test_identifier_with_digits():
    """34. Identifier: trailing digits"""
    assert Tokenizer.tokens("var1") == "var1,EOF"


def test_identifier_case_sensitive():
    """35. Identifier: case sensitivity"""
    assert Tokenizer.tokens("MyVar myvar MYVAR") == "MyVar,myvar,MYVAR,EOF"


def test_identifier_keyword_prefix():
    """36. Identifier: keyword as a prefix is not a keyword"""
    assert Tokenizer.tokens("forever") == "forever,EOF"


# ========== Operators (37-54) ==========
def test_operator_range():
    """37. Operator: .."""
    assert Tokenizer.tokens("..") == "..,EOF"


def test_operator_increment():
    """38. Operator: ++"""
    assert Tokenizer.tokens("++") == "++,EOF"


def test_operator_decrement():
    """39. Operator: --"""
    assert Tokenizer.tokens("--") == "--,EOF"


def test_operator_neq():
    """40. Operator: !="""
    assert Tokenizer.tokens("!=") == "!=,EOF"


def test_operator_le():
    """41. Operator: <="""
    assert Tokenizer.tokens("<=") == "<=,EOF"


def test_operator_ge():
    """42. Operator: >="""
    assert Tokenizer.tokens(">=") == ">=,EOF"


def test_operator_or():
    """43. Operator: ||"""
    assert Tokenizer.tokens("||") == "||,EOF"


def test_operator_and():
    """44. Operator: &&"""
    assert Tokenizer.tokens("&&") == "&&,EOF"


def test_operator_assign():
    """45. Operator: ="""
    assert Tokenizer.tokens("=") == "=,EOF"


def test_operator_lt():
    """46. Operator: <"""
    assert Tokenizer.tokens("<") == "<,EOF"


def test_operator_gt():
    """47. Operator: >"""
    assert Tokenizer.tokens(">") == ">,EOF"


def test_operator_plus():
    """48. Operator: +"""
    assert Tokenizer.tokens("+") == "+,EOF"


def test_operator_minus():
    """49. Operator: -"""
    assert Tokenizer.tokens("-") == "-,EOF"


def test_operator_mul():
    """50. Operator: *"""
    assert Tokenizer.tokens("*") == "*,EOF"


def test_operator_div():
    """51. Operator: /"""
    assert Tokenizer.tokens("/") == "/,EOF"


def test_operator_mod():
    """52. Operator: %"""
    assert Tokenizer.tokens("%") == "%,EOF"


def test_operator_not():
    """53. Operator: !"""
    assert Tokenizer.tokens("!") == "!,EOF"


def test_operator_dot():
    """54. Operator: ."""
    assert Tokenizer.tokens(".") == ".,EOF"


# ========== Separators (55-61) ==========
def test_separator_lbrace():
    """55. Separator: {"""
    assert Tokenizer.tokens("{") == "{,EOF"


def test_separator_rbrace():
    """56. Separator: }"""
    assert Tokenizer.tokens("}") == "},EOF"


def test_separator_lparen():
    """57. Separator: ("""
    assert Tokenizer.tokens("(") == "(,EOF"


def test_separator_rparen():
    """58. Separator: )"""
    assert Tokenizer.tokens(")") == "),EOF"


def test_separator_comma():
    """59. Separator: ,"""
    assert Tokenizer.tokens(",") == ",,EOF"


def test_separator_colon():
    """60. Separator: :"""
    assert Tokenizer.tokens(":") == ":,EOF"


def test_separator_arrow():
    """61. Separator: ->"""
    assert Tokenizer.tokens("->") == "->,EOF"


# ========== Integer literals (62-66) ==========
def test_integer_zero():
    """62. Integer literal: 0"""
    assert Tokenizer.tokens("0") == "0,EOF"


def test_integer_simple():
    """63. Integer literal: 42"""
    assert Tokenizer.tokens("42") == "42,EOF"


def test_integer_255():
    """64. Integer literal: 255"""
    assert Tokenizer.tokens("255") == "255,EOF"


def test_integer_multiple_underscore_groups():
    """65. Integer literal: multiple underscore groups"""
    assert Tokenizer.tokens("1_000_000") == "1_000_000,EOF"


def test_integer_large():
    """66. Integer literal: large value"""
    assert Tokenizer.tokens("123456789") == "123456789,EOF"


# ========== Float literals (67-76) ==========
def test_float_zero():
    """67. Float literal: 0.0"""
    assert Tokenizer.tokens("0.0") == "0.0,EOF"


def test_float_exponent():
    """68. Float literal: 1.23e4"""
    assert Tokenizer.tokens("1.23e4") == "1.23e4,EOF"


def test_float_exponent_upper_negative():
    """69. Float literal: 5.67E-2"""
    assert Tokenizer.tokens("5.67E-2") == "5.67E-2,EOF"


def test_float_trailing_dot():
    """70. Float literal: 1."""
    assert Tokenizer.tokens("1.") == "1.,EOF"


def test_float_leading_dot():
    """71. Float literal: .5"""
    assert Tokenizer.tokens(".5") == ".5,EOF"


def test_float_exponent_no_dot():
    """72. Float literal: 1e4 (no decimal point)"""
    assert Tokenizer.tokens("1e4") == "1e4,EOF"


def test_float_exponent_negative_no_dot():
    """73. Float literal: 2E-3"""
    assert Tokenizer.tokens("2E-3") == "2E-3,EOF"


def test_float_suffix_lower():
    """74. Float literal: 3.14f"""
    assert Tokenizer.tokens("3.14f") == "3.14f,EOF"


def test_float_suffix_upper():
    """75. Float literal: 3.14F"""
    assert Tokenizer.tokens("3.14F") == "3.14F,EOF"


def test_float_exponent_plus_sign():
    """76. Float literal: 1e+5"""
    assert Tokenizer.tokens("1e+5") == "1e+5,EOF"


# ========== Boolean literal in expression (77) ==========
def test_boolean_literals_in_expression():
    """77. Boolean literals combined with an operator"""
    assert Tokenizer.tokens("true && false") == "true,&&,false,EOF"


# ========== String literals (78-89) ==========
def test_string_empty():
    """78. String literal: empty"""
    assert Tokenizer.tokens('""') == ",EOF"


def test_string_escape_backspace():
    """79. String escape: backspace"""
    assert Tokenizer.tokens(r'"\b"') == r"\b,EOF"


def test_string_escape_formfeed():
    """80. String escape: formfeed"""
    assert Tokenizer.tokens(r'"\f"') == r"\f,EOF"


def test_string_escape_cr():
    """81. String escape: carriage return"""
    assert Tokenizer.tokens(r'"\r"') == r"\r,EOF"


def test_string_escape_newline():
    """82. String escape: newline"""
    assert Tokenizer.tokens(r'"\n"') == r"\n,EOF"


def test_string_escape_tab():
    """83. String escape: tab"""
    assert Tokenizer.tokens(r'"\t"') == r"\t,EOF"


def test_string_escape_quote():
    """84. String escape: double quote"""
    assert Tokenizer.tokens(r'"\""') == r'\",EOF'


def test_string_escape_backslash():
    """85. String escape: backslash"""
    assert Tokenizer.tokens(r'"\\"') == r"\\,EOF"


def test_string_escape_dollar():
    """86. String escape: dollar sign"""
    assert Tokenizer.tokens(r'"\$"') == r"\$,EOF"


def test_string_multiple_escapes():
    """87. String literal with several escapes"""
    assert Tokenizer.tokens(r'"line1\nline2\ttab"') == r"line1\nline2\ttab,EOF"


def test_string_content_with_spaces_and_digits():
    """88. String literal content with spaces and digits"""
    assert Tokenizer.tokens('"hello world 123"') == "hello world 123,EOF"


def test_string_content_with_punctuation():
    """89. String literal content with plain punctuation"""
    assert Tokenizer.tokens('"a,b;c:d"') == "a,b;c:d,EOF"


# ========== Illegal escape / unclosed string errors (90-97) ==========
def test_illegal_escape_hex():
    """90. Illegal escape: \\x is not a supported escape"""
    assert Tokenizer.tokens(r'"\x01"') == r"\x"


def test_illegal_escape_unicode():
    """91. Illegal escape: unicode escapes are not supported"""
    assert Tokenizer.tokens(r'"\u0041"') == r"\u"


def test_illegal_escape_digit():
    """92. Illegal escape: backslash followed by a digit"""
    assert Tokenizer.tokens(r'"\1"') == r"\1"


def test_illegal_escape_after_valid_content():
    """93. Illegal escape after valid content"""
    assert Tokenizer.tokens(r'"ab\q"') == r"ab\q"


def test_unclosed_string_eof():
    """94. Unclosed string: EOF before closing quote"""
    assert Tokenizer.tokens('"abc') == "abc"


def test_unclosed_string_newline():
    """95. Unclosed string: raw newline before closing quote"""
    assert Tokenizer.tokens('"abc\ndef') == "abc"


def test_unclosed_string_trailing_backslash():
    """96. Unclosed string: lone trailing backslash at EOF"""
    assert Tokenizer.tokens('"abc\\') == "abc\\"


def test_unclosed_string_carriage_return():
    """97. Unclosed string: raw carriage return before closing quote"""
    assert Tokenizer.tokens('"abc\rdef') == "abc"


# ========== Comments (98-104) ==========
def test_comment_block_simple():
    """98. Block comment between tokens"""
    assert Tokenizer.tokens("val /* c */ x") == "val,x,EOF"


def test_comment_block_spans_newline():
    """99. Block comment swallows an embedded newline"""
    assert Tokenizer.tokens("val /* line1\nline2 */ x") == "val,x,EOF"


def test_comment_code_before_and_after():
    """100. Code before and after a comment"""
    assert Tokenizer.tokens("1 /* mid */ 2") == "1,2,EOF"


def test_comment_line_containing_block_markers():
    """101. Line comment: block markers have no special meaning inside //"""
    assert Tokenizer.tokens("// comment /* not block */\nval") == "\n,val,EOF"


def test_comment_block_containing_line_marker():
    """102. Block comment: // has no special meaning inside /* */"""
    assert Tokenizer.tokens("/* a // b */ val") == "val,EOF"


def test_comment_block_unclosed_at_eof():
    """103. Unclosed block comment at EOF is not a lexical error"""
    assert Tokenizer.tokens("val /* unterminated") == "val,/,*,unterminated,EOF"


def test_comment_consecutive_line_comments():
    """104. Two consecutive line comments"""
    assert Tokenizer.tokens("// one\n// two\nval") == "\n,\n,val,EOF"


# ========== Whitespace (105-107) ==========
def test_whitespace_tab():
    """105. Tab is insignificant whitespace"""
    assert Tokenizer.tokens("val\tx") == "val,x,EOF"


def test_whitespace_formfeed():
    """106. Form feed is insignificant whitespace"""
    assert Tokenizer.tokens("val\fx") == "val,x,EOF"


def test_whitespace_multiple_spaces():
    """107. Multiple spaces collapse to nothing"""
    assert Tokenizer.tokens("val   x") == "val,x,EOF"


# ========== Newlines (108-110) ==========
def test_newline_between_statements():
    """108. NEWLINE is a real token between statements"""
    assert Tokenizer.tokens("val x\nval y") == "val,x,\n,val,y,EOF"


def test_newline_consecutive():
    """109. Consecutive newlines produce separate NEWLINE tokens"""
    assert Tokenizer.tokens("val\n\nx") == "val,\n,\n,x,EOF"


def test_newline_crlf():
    """110. \\r\\n forms a single NEWLINE token"""
    assert Tokenizer.tokens("val x\r\nval y") == "val,x,\r\n,val,y,EOF"


# ========== Range vs float edge cases (111-116) ==========
def test_range_simple():
    """111. Range operator: 1..2"""
    assert Tokenizer.tokens("1..2") == "1,..,2,EOF"


def test_range_four_dots():
    """112. Range operator: 1....2 (two RANGE tokens)"""
    assert Tokenizer.tokens("1....2") == "1,..,..,2,EOF"


def test_range_for_loop_bounds():
    """113. Range operator: 0..9"""
    assert Tokenizer.tokens("0..9") == "0,..,9,EOF"


def test_range_identifiers():
    """114. Range operator between identifiers"""
    assert Tokenizer.tokens("a..b") == "a,..,b,EOF"


def test_range_with_float_end():
    """115. Range operator followed by a float"""
    assert Tokenizer.tokens("1..2.5") == "1,..,2.5,EOF"


def test_range_trailing_no_operand():
    """116. Range operator with nothing following"""
    assert Tokenizer.tokens("1..") == "1,..,EOF"


# ========== Complex / mixed token sequences (117-128) ==========
def test_sequence_function_call():
    """117. Function call tokens"""
    assert Tokenizer.tokens("foo(1, 2)") == "foo,(,1,,,2,),EOF"


def test_sequence_data_class_header():
    """118. Data class header tokens"""
    assert (
        Tokenizer.tokens("data class Point(x: Int, y: Int)")
        == "data,class,Point,(,x,:,Int,,,y,:,Int,),EOF"
    )


def test_sequence_for_in_range():
    """119. For-in-range header tokens"""
    assert Tokenizer.tokens("for (i in 0..9)") == "for,(,i,in,0,..,9,),EOF"


def test_sequence_when_tokens():
    """120. When statement tokens"""
    assert Tokenizer.tokens("when (x) { 1 -> 2 }") == "when,(,x,),{,1,->,2,},EOF"


def test_sequence_arrow():
    """121. Arrow token in a when branch"""
    assert Tokenizer.tokens("1 -> 2") == "1,->,2,EOF"


def test_sequence_assignment():
    """122. Assignment expression tokens"""
    assert Tokenizer.tokens("x = y + 1") == "x,=,y,+,1,EOF"


def test_sequence_logical_expression():
    """123. Logical expression tokens"""
    assert Tokenizer.tokens("a && b || !c") == "a,&&,b,||,!,c,EOF"


def test_sequence_comparison_chain():
    """124. Comparison chain tokens"""
    assert Tokenizer.tokens("a <= b && b <= c") == "a,<=,b,&&,b,<=,c,EOF"


def test_sequence_member_access_chain():
    """125. Member access chain tokens"""
    assert Tokenizer.tokens("a.b.c") == "a,.,b,.,c,EOF"


def test_sequence_nested_parens():
    """126. Nested parentheses tokens"""
    assert Tokenizer.tokens("((1))") == "(,(,1,),),EOF"


def test_sequence_print_call_with_string():
    """127. printString call tokens"""
    assert Tokenizer.tokens('printString("hi")') == "printString,(,hi,),EOF"


def test_sequence_postfix_and_prefix_combo():
    """128. Postfix and prefix operator tokens combined"""
    assert Tokenizer.tokens("x++ + --y") == "x,++,+,--,y,EOF"


# ========== More lexical errors (129-131) ==========
def test_unrecognized_char_hash():
    """129. Lexical error: unrecognized character #"""
    assert Tokenizer.tokens("#") == "#"


def test_unrecognized_char_backtick():
    """130. Lexical error: unrecognized character `"""
    assert Tokenizer.tokens("`") == "`"


def test_unrecognized_char_after_valid_tokens():
    """131. Lexical error after valid tokens"""
    assert Tokenizer.tokens("val x = @") == "val,x,=,@"
