from engine import Calculator, CalcError

HELP = """examples: 2+3*4   sin(30)   sqrt(16)   5!   50%   2^10   2pi
ans = last result
deg / rad   change angle mode
history     show old results
m+ m- mr mc memory (works on the last result)
quit        exit
"""


def run():
    calc = Calculator()
    print("Calculator - type help for commands, quit to leave")

    while True:
        try:
            line = input("> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if line == "":
            continue
        if line in ("quit", "exit", "q"):
            break

        if line == "help":
            print(HELP)
        elif line == "deg":
            calc.degrees = True
            print("degrees")
        elif line == "rad":
            calc.degrees = False
            print("radians")
        elif line == "history":
            for expr, result in calc.history:
                print("  " + expr + " = " + result)
        elif line == "m+":
            calc.mem_add(calc.ans)
            print("M =", calc.show(calc.memory))
        elif line == "m-":
            calc.mem_sub(calc.ans)
            print("M =", calc.show(calc.memory))
        elif line == "mr":
            print(calc.show(calc.memory))
        elif line == "mc":
            calc.mem_clear()
            print("memory cleared")
        else:
            try:
                print(calc.show(calc.calculate(line)))
            except CalcError as err:
                print("error:", err)
