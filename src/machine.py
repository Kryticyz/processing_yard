##
# All Machines must satisfy these requirements
#
# built by Tynan Matthews
# tynan@matthews.solutions
# 09/12/2025
#
from typing import Any, Dict, Protocol, runtime_checkable

from src.types import Report


@runtime_checkable
class Machine(Protocol):
    name: str
    config: Dict[str, Any]

    def validate_config(self) -> bool:
        """Ensures Machine has all required config to operate"""
        ...

    def __str__(self):
        return f"Name: {self.name}, config: {self.config}"

    def run(self) -> Report:
        """Execute processing"""
        ...
