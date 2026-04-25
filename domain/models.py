from dataclasses import dataclass
from datetime import datetime

@dataclass
class DataPoint:
    date: datetime
    value: float