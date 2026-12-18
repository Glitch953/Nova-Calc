import argparse
import sys

from engine import Calculator, CalcError


def main():
    parser = argparse.ArgumentParser(description="Nova Calc")
    parser.add_argument("expression", nargs="*", help="calculate this and exit")
    parser.add_argument("--cli", action="store_true", help="use the terminal version")
    parser.add_argument("--rad", action="store_true", help="angles in radians")
    args = parser.parse_args()

    if args.expression:
        calc = Calculator()
        calc.degrees = not args.rad
        try:
            print(calc.show(calc.calculate(" ".join(args.expression))))
        except CalcError as err:
            print("error:", err, file=sys.stderr)
            sys.exit(1)
        return

    if not args.cli:
        try:
            import gui
        except ImportError:
            print("tkinter not found, using terminal mode")
        else:
            gui.run()
            return

    import cli
    cli.run()


if __name__ == "__main__":
    main()
