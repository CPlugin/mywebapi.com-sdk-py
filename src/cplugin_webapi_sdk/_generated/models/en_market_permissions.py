from enum import Enum

class EnMarketPermissions(str, Enum):
    BOOK = "Book"
    NONE = "None"

    def __str__(self) -> str:
        return str(self.value)
