from dataclasses import dataclass
from infra.descriptors import PositiveFloat 

class ModelParamsBase:
    # use descriptors at class level
    sigma = PositiveFloat()
    r = NonNegativeFloat()

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(sigma={self.sigma}, r={self.r})"

@dataclass
class MarketInputs:
    spot: float
    strike: float
    maturity: float  
    dividend_yield: float = 0.0
    underlier: str = "EQUITY"

    def __post_init__(self) -> None:
        if self.spot <= 0:
            raise ValueError("Spot must be > 0")
        if self.strike <= 0:
            raise ValueError("Strike must be > 0")

    @property
    def is_call(self) -> bool:
        # could later allow puts
        return True

@dataclass
class MertonJumpParams(ModelParamsBase):
    lambda_: float    # jump intensity
    mu_j: float       # mean jump size (log)
    sigma_j: float    # jump volatility


# !!??? USE THE PositiveFloat descriptor !!
    def __post_init__(self) -> None:
        if self.lambda_ < 0:
            raise ValueError("Jump intensity must be >= 0")

            