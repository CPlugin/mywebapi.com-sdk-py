from enum import Enum

class Mt4BodyState(str, Enum):
    AVAILABLE = "Available"
    MALFORMED = "Malformed"
    NOTINCLUDED = "NotIncluded"
    NOTREPORTED = "NotReported"

    def __str__(self) -> str:
        return str(self.value)
