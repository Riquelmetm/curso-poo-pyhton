from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def getArea(self) -> float:
        pass

    @abstractmethod
    def getPerimeter(self) -> float:
        pass

    @abstractmethod
    def getName(self) -> str:
        pass


class Point2d:
    def __init__(self, y, x):
        self.y = y
        self.x = x

    def __str__(self):
        return f"{self.x}, {self.y}"

    