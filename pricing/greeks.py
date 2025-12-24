"""
Greeks calculation mixin for option pricing engines.
Provides stub implementations that desk quants can override.
"""
from typing import Dict

class GreeksMixin:
    """Mixin providing Delta, Gamma, Vega, Theta, Rho calculations."""
    
    def greeks(self) -> Dict[str, float]:
        """Returns all Greeks as a dictionary."""
        return {
            "Delta": self.delta(),
            "Gamma": self.gamma(),
            "Vega":  self.vega(),
            "Theta": self.theta(),
            "Rho":   self.rho(),
        }
    
    def delta(self) -> float:
        
        return 0.0  
    
    def gamma(self) -> float:
        
        return 0.0
    
    def vega(self) -> float:
        
        return 0.0
    
    def theta(self) -> float:
        
        return 0.0
    
    def rho(self) -> float:
        
        return 0.0


