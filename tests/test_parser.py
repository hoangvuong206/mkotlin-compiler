"""
Parser test cases for MKotlin compiler.
"""

from tests.utils import Parser


# ========== Simple Test Cases (10 types) ==========
def test_empty_program():
    """1. Empty program"""
    assert Parser.parse("") == "success"


def test_hello_world():
    """2. Program with main function"""
    src = 'fun main() {\n    printString("Hello, World!")\n}'
    assert Parser.parse(src) == "success"


def test_data_class():
    """3. Data class declaration"""
    assert Parser.parse("data class Point(x: Int, y: Int)") == "success"


def test_val_decl():
    """4. Variable declaration"""
    assert Parser.parse("fun main() {\n  val x = 10\n}") == "success"


def test_var_with_type():
    """5. Variable with type annotation"""
    assert Parser.parse("fun main() {\n  var x: Int = 10\n}") == "success"


def test_if_else():
    """6. If statement"""
    src = "fun main() {\n  if (x > 0) printInt(1) else printInt(0)\n}"
    assert Parser.parse(src) == "success"


def test_while():
    """7. While statement"""
    src = "fun main() {\n  while (i < 10) {\n    i++\n  }\n}"
    assert Parser.parse(src) == "success"


def test_for_in_range():
    """8. For-in-range statement"""
    src = "fun main() {\n  for (i in 0 .. 9) {\n    printInt(i)\n  }\n}"
    assert Parser.parse(src) == "success"


def test_when():
    """9. When statement"""
    src = "fun main() {\n  when (d) {\n    1 -> printInt(1)\n    else -> printInt(0)\n  }\n}"
    assert Parser.parse(src) == "success"


def test_syntax_error():
    """10. Syntax error"""
    assert Parser.parse("fun main( {\n}") != "success"


# ========== Function declarations (11-18) ==========
def test_func_no_params():
    """11. Function with no parameters"""
    assert Parser.parse("fun greet() {\n}") == "success"


def test_func_one_param_with_return_type():
    """12. Function with one parameter and a return type"""
    src = "fun square(x: Int): Int {\n  return x * x\n}"
    assert Parser.parse(src) == "success"


def test_func_multiple_params():
    """13. Function with several parameters"""
    src = "fun add3(a: Int, b: Int, c: Int): Int {\n  return a + b + c\n}"
    assert Parser.parse(src) == "success"


def test_func_inferred_return_type():
    """14. Function without a return type annotation"""
    src = "fun add(x: Int, y: Int) {\n  return x + y\n}"
    assert Parser.parse(src) == "success"


def test_func_explicit_unit_return_type():
    """15. Function returning Unit explicitly"""
    assert Parser.parse("fun main(): Unit {\n}") == "success"


def test_func_empty_body():
    """16. Function with an empty body"""
    assert Parser.parse("fun main() {\n}") == "success"


def test_func_nested_call_argument():
    """17. Function call nested inside another call"""
    assert Parser.parse("fun main() {\n  printInt(add(1, 2))\n}") == "success"


def test_func_call_before_declaration():
    """18. Function used before its declaration (parser doesn't check order)"""
    src = "fun main() {\n  helper()\n}\nfun helper() {\n}"
    assert Parser.parse(src) == "success"


# ========== Data class declarations (19-23) ==========
def test_data_class_one_member():
    """19. Data class with one member"""
    assert Parser.parse("data class Box(v: Int)") == "success"


def test_data_class_multiple_members():
    """20. Data class with several members of different types"""
    src = "data class Person(name: String, age: Int, height: Float)"
    assert Parser.parse(src) == "success"


def test_data_class_member_of_another_class_type():
    """21. Data class member whose type is another data class"""
    src = "data class Line(a: Point, b: Point)\ndata class Point(x: Int, y: Int)"
    assert Parser.parse(src) == "success"


def test_mixed_top_level_declarations():
    """22. Data classes and functions interleaved at top level"""
    src = "data class A(x: Int)\nfun main() {\n}\ndata class B(y: Int)"
    assert Parser.parse(src) == "success"


def test_data_class_empty_members():
    """23. Data class with zero members"""
    assert Parser.parse("data class Empty()") == "success"


# ========== Variable declarations (24-30) ==========
def test_val_explicit_type():
    """24. val with an explicit type annotation"""
    assert Parser.parse("fun main() {\n  val x: Int = 10\n}") == "success"


def test_var_typed_no_initializer():
    """25. var with a type annotation and no initializer"""
    assert Parser.parse("fun main() {\n  var x: Int\n}") == "success"


def test_var_bare_no_type_no_initializer():
    """26. var with neither a type nor an initializer"""
    assert Parser.parse("fun main() {\n  var x\n}") == "success"


def test_var_inferred_with_initializer():
    """27. var with an initializer and no type annotation"""
    assert Parser.parse("fun main() {\n  var x = 10\n}") == "success"


def test_val_without_initializer_is_syntactically_valid():
    """28. val without an initializer parses (checked later by the semantic checker)"""
    assert Parser.parse("fun main() {\n  val x: Int\n}") == "success"


def test_multiple_var_decls():
    """29. Several variable declarations in sequence"""
    assert Parser.parse("fun main() {\n  var a = 1\n  var b = 2\n}") == "success"


def test_var_decl_data_class_type():
    """30. var declared with a data class type"""
    assert Parser.parse("fun main() {\n  var p: Point\n}") == "success"


# ========== Statements (31-40) ==========
def test_empty_block_statement():
    """31. An empty block used as a statement"""
    assert Parser.parse("fun main() {\n  {\n  }\n}") == "success"


def test_nested_blocks():
    """32. Blocks nested inside blocks"""
    src = "fun main() {\n  {\n    {\n      val x = 1\n    }\n  }\n}"
    assert Parser.parse(src) == "success"


def test_break_inside_while():
    """33. break inside a while loop"""
    assert Parser.parse("fun main() {\n  while (true) {\n    break\n  }\n}") == "success"


def test_continue_inside_for():
    """34. continue inside a for loop"""
    src = "fun main() {\n  for (i in 0..9) {\n    continue\n  }\n}"
    assert Parser.parse(src) == "success"


def test_return_with_value():
    """35. return with a value"""
    assert Parser.parse("fun f(): Int {\n  return 1\n}") == "success"


def test_return_without_value():
    """36. return without a value"""
    assert Parser.parse("fun f() {\n  return\n}") == "success"


def test_expr_statement_call():
    """37. Expression statement: function call"""
    assert Parser.parse("fun main() {\n  printInt(1)\n}") == "success"


def test_expr_statement_assignment():
    """38. Expression statement: assignment"""
    assert Parser.parse("fun main() {\n  x = 5\n}") == "success"


def test_expr_statement_postfix_increment():
    """39. Expression statement: postfix increment"""
    assert Parser.parse("fun main() {\n  x++\n}") == "success"


def test_expr_statement_prefix_decrement():
    """40. Expression statement: prefix decrement"""
    assert Parser.parse("fun main() {\n  --x\n}") == "success"


# ========== If (41-47) ==========
def test_if_without_else():
    """41. if without an else branch"""
    src = "fun main() {\n  if (a) {\n    printInt(1)\n  }\n}"
    assert Parser.parse(src) == "success"


def test_if_else_with_blocks():
    """42. if/else with block bodies"""
    src = "fun main() {\n  if (a) {\n    printInt(1)\n  } else {\n    printInt(0)\n  }\n}"
    assert Parser.parse(src) == "success"


def test_dangling_else_binds_to_nearest_if():
    """43. Dangling else binds to the nearest if"""
    assert Parser.parse("fun main() {\n  if (a) if (b) c else d\n}") == "success"


def test_if_expression_in_declaration():
    """44. if used as an expression"""
    src = "fun main() {\n  val m = if (a > b) a else b\n}"
    assert Parser.parse(src) == "success"


def test_if_expression_with_block_is_invalid():
    """45. if expression branches cannot be blocks"""
    src = "fun main() {\n  val x = if (a) { 1 } else { 2 }\n}"
    assert Parser.parse(src) != "success"


def test_if_newline_before_body_brace():
    """46. Newline allowed before an if body block"""
    src = "fun main() {\n  if (a)\n  {\n    printInt(1)\n  }\n}"
    assert Parser.parse(src) == "success"


def test_if_else_if_chain():
    """47. if / else if / else chain"""
    src = (
        "fun main() {\n"
        "  if (a) {\n    printInt(1)\n  } else if (b) {\n    printInt(2)\n"
        "  } else {\n    printInt(3)\n  }\n}"
    )
    assert Parser.parse(src) == "success"


# ========== While (48-50) ==========
def test_while_newline_before_body_brace():
    """48. Newline allowed before a while body block"""
    src = "fun main() {\n  while (i < 10)\n  {\n    i++\n  }\n}"
    assert Parser.parse(src) == "success"


def test_while_single_statement_body():
    """49. while with a non-block body"""
    assert Parser.parse("fun main() {\n  while (i < 10) i++\n}") == "success"


def test_nested_while():
    """50. Nested while loops"""
    src = "fun main() {\n  while (a) {\n    while (b) {\n      break\n    }\n  }\n}"
    assert Parser.parse(src) == "success"


# ========== For (51-53) ==========
def test_for_single_statement_body():
    """51. for with a non-block body"""
    assert Parser.parse("fun main() {\n  for (i in 0..9) printInt(i)\n}") == "success"


def test_for_newline_before_body_brace():
    """52. Newline allowed before a for body block"""
    src = "fun main() {\n  for (i in a..b)\n  {\n    printInt(i)\n  }\n}"
    assert Parser.parse(src) == "success"


def test_nested_for():
    """53. Nested for loops"""
    src = "fun main() {\n  for (i in 0..2) {\n    for (j in 0..2) {\n      printInt(i)\n    }\n  }\n}"
    assert Parser.parse(src) == "success"


# ========== When (54-62) ==========
def test_when_conditionless_form():
    """54. when without a subject (boolean guards)"""
    src = (
        'fun main() {\n  when {\n    a > 0 -> printString("pos")\n'
        '    else -> printString("other")\n  }\n}'
    )
    assert Parser.parse(src) == "success"


def test_when_multiple_labels():
    """55. when branch with several comma-separated labels"""
    src = "fun main() {\n  when (d) {\n    1, 2, 3 -> printInt(1)\n    else -> printInt(0)\n  }\n}"
    assert Parser.parse(src) == "success"


def test_when_expression_with_else():
    """56. when used as an expression"""
    src = "fun main() {\n  val x = when (d) {\n    1 -> 10\n    else -> 0\n  }\n}"
    assert Parser.parse(src) == "success"


def test_when_empty_branch_list():
    """57. when with no branches at all"""
    assert Parser.parse("fun main() {\n  when (a) { }\n}") == "success"


def test_when_branches_separated_by_semicolon():
    """58. when branches separated by a semicolon"""
    assert Parser.parse("fun main() {\n  when (d) { 1 -> 10; else -> 0 }\n}") == "success"


def test_when_statement_without_else():
    """59. when statement is allowed to omit else"""
    src = "fun main() {\n  when (d) {\n    1 -> printInt(1)\n  }\n}"
    assert Parser.parse(src) == "success"


def test_when_expression_without_else_still_parses():
    """60. when expression missing else still parses (checked later semantically)"""
    src = "fun main() {\n  val x = when (d) {\n    1 -> 10\n  }\n}"
    assert Parser.parse(src) == "success"


def test_when_newline_before_brace_is_invalid():
    """61. Newline is not allowed before a when's brace"""
    assert Parser.parse("fun main() {\n  when (x)\n  {\n  }\n}") != "success"


def test_nested_when():
    """62. when nested inside a when branch"""
    src = (
        "fun main() {\n  when (a) {\n    1 -> {\n      when (b) {\n"
        "        else -> printInt(0)\n      }\n    }\n    else -> printInt(1)\n  }\n}"
    )
    assert Parser.parse(src) == "success"


# ========== Expressions (63-78) ==========
def test_expr_arithmetic_precedence():
    """63. Multiplicative binds tighter than additive"""
    assert Parser.parse("fun main() {\n  val x = 1 + 2 * 3\n}") == "success"


def test_expr_parenthesized():
    """64. Parenthesized sub-expression"""
    assert Parser.parse("fun main() {\n  val x = (1 + 2) * 3\n}") == "success"


def test_expr_unary_chain():
    """65. Unary plus and minus"""
    assert Parser.parse("fun main() {\n  val x = -1 + +2\n}") == "success"


def test_expr_logical_not():
    """66. Logical not"""
    assert Parser.parse("fun main() {\n  val b = !flag\n}") == "success"


def test_expr_postfix_on_member():
    """67. Postfix increment applied to a member access"""
    assert Parser.parse("fun main() {\n  p.x++\n}") == "success"


def test_expr_member_access_chain():
    """68. Multi-level member access"""
    assert Parser.parse("fun main() {\n  val z = a.b.c\n}") == "success"


def test_expr_constructor_call_member_access():
    """69. Member access on a constructor call result"""
    assert Parser.parse("fun main() {\n  printInt(Point(1, 2).x)\n}") == "success"


def test_expr_chained_assignment():
    """70. Chained (right-associative) assignment"""
    assert Parser.parse("fun main() {\n  x = y = z = 10\n}") == "success"


def test_expr_relational_with_parens():
    """71. Parenthesized relational operands compared with equality"""
    src = "fun main() {\n  val ok = (a < b) == (c > d)\n}"
    assert Parser.parse(src) == "success"


def test_expr_range_outside_for():
    """72. Range expression is syntactically valid outside for (checker restricts it)"""
    assert Parser.parse("fun main() {\n  val r = 1..5\n}") == "success"


def test_expr_call_zero_arguments():
    """73. Call with zero arguments"""
    assert Parser.parse("fun main() {\n  foo()\n}") == "success"


def test_expr_call_complex_arguments():
    """74. Call with compound argument expressions"""
    assert Parser.parse("fun main() {\n  foo(a + b, c * d)\n}") == "success"


def test_expr_call_then_member_access():
    """75. Call followed by member access"""
    assert Parser.parse("fun main() {\n  val v = getPoint().x\n}") == "success"


def test_expr_double_parens():
    """76. Doubly parenthesized expression"""
    assert Parser.parse("fun main() {\n  val x = ((1))\n}") == "success"


def test_expr_mixed_and_or_precedence():
    """77. && binds tighter than ||"""
    assert Parser.parse("fun main() {\n  val b = a && b || c && d\n}") == "success"


def test_expr_equality_of_arithmetic():
    """78. Equality of two arithmetic expressions"""
    assert Parser.parse("fun main() {\n  val b = a + 1 == b - 1\n}") == "success"


# ========== Layout / newline rules (79-90) ==========
def test_newline_before_func_brace_is_invalid():
    """79. Newline before a function body brace is invalid"""
    assert Parser.parse("fun main()\n{\n}") != "success"


def test_empty_param_parens_with_newline_is_invalid():
    """80. Newline inside empty parameter parentheses is invalid"""
    assert Parser.parse("fun main(\n) {\n}") != "success"


def test_empty_argument_parens_with_newline_is_invalid():
    """81. Newline inside empty argument parentheses is invalid"""
    assert Parser.parse("fun main() {\n  getPoint(\n)\n}") != "success"


def test_expression_across_newline_is_invalid():
    """82. An expression cannot span a newline"""
    assert Parser.parse("fun main() {\n  val x = 1 +\n  2\n}") != "success"


def test_missing_separator_between_statements_is_invalid():
    """83. Two statements on the same line need a separator"""
    assert Parser.parse("fun main() { {} break }") != "success"


def test_single_statement_needs_no_trailing_separator():
    """84. A single statement needs no separator before the closing brace"""
    assert Parser.parse("fun main() { continue }") == "success"


def test_double_semicolons_between_declarations():
    """85. sep+ allows repeated semicolons between declarations"""
    assert Parser.parse("fun main() {} ;; fun cal() {}") == "success"


def test_multiple_blank_lines_between_statements():
    """86. Several consecutive newlines between statements are allowed"""
    assert Parser.parse("fun main() {\n\n\n  val x = 1\n}") == "success"


def test_newline_immediately_after_open_brace():
    """87. Newlines directly after a block's opening brace are allowed"""
    assert Parser.parse("fun main() {\n\n  val x = 1\n}") == "success"


def test_trailing_separator_after_last_statement():
    """88. A trailing separator after the last statement is optional but allowed"""
    assert Parser.parse("fun main() {\n  val x = 1\n\n}") == "success"


def test_leading_blank_lines_before_first_declaration():
    """89. Leading blank lines before the first top-level declaration"""
    assert Parser.parse("\n\nfun main() {\n}") == "success"


def test_semicolon_then_newline_mixed_separators():
    """90. A semicolon followed by a newline is still a valid separator run"""
    src = "fun main() {\n  val x = 1;\n  val y = 2\n}"
    assert Parser.parse(src) == "success"


# ========== Invalid syntax variety (91-100) ==========
def test_unmatched_opening_brace():
    """91. Unmatched opening brace"""
    assert Parser.parse("fun main() {\n  val x = 1\n") != "success"


def test_missing_colon_in_param():
    """92. Parameter missing its colon"""
    assert Parser.parse("fun f(x Int) {\n}") != "success"


def test_missing_arrow_in_when_branch():
    """93. When branch missing its arrow"""
    assert Parser.parse("fun main() {\n  when (a) {\n    1 printInt(1)\n  }\n}") != "success"


def test_keyword_used_as_identifier():
    """94. A keyword cannot be used as an identifier"""
    assert Parser.parse("fun main() {\n  val val = 1\n}") != "success"


def test_missing_closing_paren_in_call():
    """95. Call missing its closing parenthesis"""
    assert Parser.parse("fun main() {\n  printInt(1\n}") != "success"


def test_data_class_missing_parens():
    """96. Data class header missing its parentheses"""
    assert Parser.parse("data class Point x: Int, y: Int") != "success"


def test_if_missing_condition_parens():
    """97. if condition must be parenthesized"""
    assert Parser.parse("fun main() {\n  if a printInt(1)\n}") != "success"


def test_for_missing_in_keyword():
    """98. for header missing the in keyword"""
    assert Parser.parse("fun main() {\n  for (i 0..9) printInt(i)\n}") != "success"


def test_else_without_matching_if():
    """99. else with no preceding if is not a valid statement"""
    assert Parser.parse("fun main() {\n  else printInt(1)\n}") != "success"


def test_return_two_expressions_without_operator():
    """100. Two expressions with no operator or separator between them"""
    assert Parser.parse("fun f(): Int {\n  return 1 2\n}") != "success"
