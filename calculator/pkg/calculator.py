from collections.abc import Callable

class Calculator:
    def __init__(self) -> None:
        self.operators: dict[str, Callable[[float, float], float]] = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b,
        }
        self.precedence: dict[str, int] = {
            "+": 1,
            "-": 1,
            "*": 2,
            "/": 2,
        }

    def evaluate(self, expression: str) -> float | None:
        if not expression or expression.isspace():
            return None
        tokens = expression.strip().split()
        return self._evaluate_infix(tokens)

    def _evaluate_infix(self, tokens: list[str]) -> float:
        values: list[float] = []
        operators: list[str] = []
        for token in tokens:
            if token in self.operators:
                # Handle operator precedence
                while (operators and operators[-1] in self.operators and
                       self.precedence[token] <= self.precedence[operators[-1]]):
                    self._apply_operator(operators, values)
                operators.append(token)
            else:
                try:
                    values.append(float(token))
                except ValueError:
                    raise ValueError(f"Invalid token: {token}")

        # Apply remaining operators
        while operators:
            self._apply_operator(operators, values)
        return values[0] if len(values) == 1 else None

    def _apply_operator(self, operators: list[str], values: list[float]) -> None:
        if not operators:
            return
        operator = operators.pop()
        b = values.pop()
        a = values.pop() if operator != "^" else values[-len(values):-1]
        result = self.operators[operator](a, b)
        values.append(result)

if __name__ == "__main__":
    calculator = Calculator()
    expression = "3 + 7 * 2"
    try:
        result = calculator.evaluate(expression)
        print(f"{expression} = {result}")
    except Exception as e:
        print(f"Error: {e}")