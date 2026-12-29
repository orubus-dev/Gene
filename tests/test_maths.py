import unittest

from gene.maths import eval_ast, parse_expr, render


class TestExpressionRendering(unittest.TestCase):
    def test_grouping_survives_rendering(self):
        for expression in ("9-(4-1)", "9-(4+1)", "-(2+3)", "2^(1+2)",
                           "2^(3*2)", "(2^3)^2", "2^(-2)", "2^(6/3)"):
            with self.subTest(expression=expression):
                tree = parse_expr(expression)
                self.assertEqual(parse_expr(render(tree)), tree)

    def test_python_power_alias_is_infix_and_right_associative(self):
        self.assertEqual(eval_ast(parse_expr("2**3**2"), {}), 512)
        self.assertEqual(eval_ast(parse_expr("-2**2"), {}), -4)
        with self.assertRaises(ValueError):
            parse_expr("**2 3")
