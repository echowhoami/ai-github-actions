from abc import ABC, abstractmethod

class Strategy(ABC):
    @abstractmethod
    def execute(self, a, b):
        pass

class AddStrategy(Strategy):
    def execute(self, a, b):
        return a + b

class SubtractStrategy(Strategy):
    def execute(self, a, b):
        return a - b

class MultiplyStrategy(Strategy):
    def execute(self, a, b):
        return a * b

class Context:
    def __init__(self, strategy: Strategy):
        self._strategy = strategy

    @property
    def strategy(self) -> Strategy:
        return self._strategy

    @strategy.setter
    def strategy(self, strategy: Strategy):
        self._strategy = strategy

    def execute_strategy(self, a, b):
        return self._strategy.execute(a, b)

if __name__ == "__main__":
    context = Context(AddStrategy())
    print(f"10 + 5 = {context.execute_strategy(10, 5)}")

    context.strategy = SubtractStrategy()
    print(f"10 - 5 = {context.execute_strategy(10, 5)}")

    context.strategy = MultiplyStrategy()
    print(f"10 * 5 = {context.execute_strategy(10, 5)}")
