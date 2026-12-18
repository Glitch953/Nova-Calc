import ast
import math
import operator
import re


class CalcError(Exception):
    pass


BINARY = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}
CONSTANTS = {"pi": math.pi, "e": math.e}

MAX_POWER = 10000
MAX_FACT = 1000


def factorial(n):
    if n != int(n) or n < 0:
        raise CalcError("factorial needs a whole number >= 0")
    if n > MAX_FACT:
        raise CalcError("number too big for factorial")
    return math.factorial(int(n))


def clean(text):
    # turn the nice symbols into something python understands
    text = text.strip()
    for old, new in (("×", "*"), ("÷", "/"), ("−", "-"),
                     ("√", "sqrt"), ("π", "pi"), ("^", "**")):
        text = text.replace(old, new)

    text = re.sub(r"(\d+(?:\.\d+)?)!", r"factorial(\1)", text)   # 5! -> factorial(5)
    text = re.sub(r"(\d+(?:\.\d+)?)%", r"(\1/100)", text)        # 50% -> (50/100)

    # 2pi -> 2*pi, 2(3+4) -> 2*(3+4), (1)(2) -> (1)*(2)
    text = re.sub(r"(\d|\))\s*(?=[a-zA-Z(])", r"\1*", text)
    text = re.sub(r"\)\s*(?=\d)", r")*", text)
    return text


class Calculator:
    def __init__(self):
        self.degrees = True
        self.memory = 0
        self.ans = 0
        self.history = []

    def trig_in(self, x):
        return math.radians(x) if self.degrees else x

    def trig_out(self, x):
        return math.degrees(x) if self.degrees else x

    def functions(self):
        return {
            "sin": lambda x: math.sin(self.trig_in(x)),
            "cos": lambda x: math.cos(self.trig_in(x)),
            "tan": lambda x: math.tan(self.trig_in(x)),
            "asin": lambda x: self.trig_out(math.asin(x)),
            "acos": lambda x: self.trig_out(math.acos(x)),
            "atan": lambda x: self.trig_out(math.atan(x)),
            "sqrt": math.sqrt,
            "cbrt": lambda x: math.copysign(abs(x) ** (1 / 3), x),
            "ln": math.log,
            "log": math.log10,
            "exp": math.exp,
            "abs": abs,
            "floor": math.floor,
            "ceil": math.ceil,
            "round": round,
            "factorial": factorial,
            "min": min,
            "max": max,
        }

    def walk(self, node, funcs):
        if isinstance(node, ast.Expression):
            return self.walk(node.body, funcs)

        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in BINARY:
            left = self.walk(node.left, funcs)
            right = self.walk(node.right, funcs)
            if isinstance(node.op, ast.Pow) and abs(right) > MAX_POWER:
                raise CalcError("power is too big")
            return BINARY[type(node.op)](left, right)

        if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY:
            return UNARY[type(node.op)](self.walk(node.operand, funcs))

        if isinstance(node, ast.Name):
            if node.id == "ans":
                return self.ans
            if node.id in CONSTANTS:
                return CONSTANTS[node.id]
            raise CalcError("unknown name: " + node.id)

        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            name = node.func.id
            if name not in funcs or node.keywords:
                raise CalcError("unknown function: " + name)
            args = [self.walk(a, funcs) for a in node.args]
            return funcs[name](*args)

        raise CalcError("can't read that expression")

    def calculate(self, expr):
        if not expr.strip():
            raise CalcError("nothing to calculate")

        try:
            tree = ast.parse(clean(expr), mode="eval")
            result = self.walk(tree, self.functions())
        except CalcError:
            raise
        except ZeroDivisionError:
            raise CalcError("can't divide by zero")
        except OverflowError:
            raise CalcError("result is too big")
        except (ValueError, TypeError) as err:
            raise CalcError("math error: " + str(err))
        except SyntaxError:
            raise CalcError("syntax error")

        if isinstance(result, complex):
            raise CalcError("complex numbers aren't supported")

        self.ans = result
        self.history.append((expr.strip(), self.show(result)))
        return result

    def show(self, value):
        if isinstance(value, int):
            return str(value)
        if value != value or value in (math.inf, -math.inf):
            return str(value)
        if value == int(value) and abs(value) < 1e15:
            return str(int(value))
        return format(value, ".12g")

    # memory buttons
    def mem_add(self, value):
        self.memory += value

    def mem_sub(self, value):
        self.memory -= value

    def mem_clear(self):
        self.memory = 0
