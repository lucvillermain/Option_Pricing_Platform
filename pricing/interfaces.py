from abc import ABC, abstractmethod
from typing import Protocol,Callable, runtime_checkable, Dict, Any

class PricingEngine(ABC):
    # Two abstract methods used as a blueprint for the other classes
    # An option always has a price and greeks associated to it, hence the choice of abstract classes
    @abstractmethod
    def price(self) -> float:
        pass

    @abstractmethod
    def greeks(self) -> Dict[str, float]:
        pass

    # one added method to treat the engine like a first-class function 
    # Now we can write price = engine() instead of price = engine.price()
    def __call__(self) -> float:
        return self.price()

@runtime_checkable
class SupportsPricing(Protocol):
    # Duck typing: any class with price() + greeks() works
    def price(self) -> float: 
        pass
    def greeks(self) -> Dict[str, float]: 
        pass

# PriceStrategy is a type alias for a callable that takes no arguments and returns a float
PriceStrategy = Callable[[], float]
# GreeksStrategy is a type alias for a callable that takes no arguments and returns a float
GreeksStrategy = Callable[[], Dict[str, float]]


