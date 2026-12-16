from enum import Enum

class CommissionType(str, Enum):
    MONEY = "Money"
    PERCENT = "Percent"
    PIPS = "Pips"

    def __str__(self) -> str:
        return str(self.value)
