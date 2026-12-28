import ast
import operator

ALLOWED = {ast.Add: operator.add, ast.Sub: operator.sub,
           ast.Mult: operator.mul, ast.Div: operator.truediv,
           ast.Pow: operator.pow, ast.USub: operator.neg}


def _eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in ALLOWED:
        return ALLOWED[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in ALLOWED:
        return ALLOWED[type(node.op)](_eval(node.operand))
    raise ValueError("Unsupported expression")


def safe_calculate(expr):
    """Calculator tool. Uses AST instead of eval() for safety."""
    expr = str(expr).strip()
    if not expr or len(expr) > 100:
        return {"status": "error", "error_type": "syntax",
                "message": "Expression khaali ya boht lambi hai"}
    try:
        result = _eval(ast.parse(expr, mode="eval").body)
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        return {"status": "success", "result": result}
    except ZeroDivisionError:
        return {"status": "error", "error_type": "division_by_zero",
                "message": "Division by zero is undefined"}
    except Exception:
        return {"status": "error", "error_type": "syntax",
                "message": f"Expression '{expr}' don't understand"}
