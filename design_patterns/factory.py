"""Factory Method pattern example."""
from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def draw(self) -> str: ...


class Circle(Shape):
    def draw(self) -> str: return "circle"


class Square(Shape):
    def draw(self) -> str: return "square"


def shape_factory(kind: str) -> Shape:
    return {"circle": Circle, "square": Square}[kind]()
