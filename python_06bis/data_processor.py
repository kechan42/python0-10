import abc
from typing import Any


class DataProcessor(abc.ABC):
    def __init__(self) -> None:
        self._record: list[str] = []
        self._previous: int = 0
        self._number: int = 0

    @abc.abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abc.abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        msg = (self._number, self._record[self._previous])
        if len(self._record) == 0:
            raise IndexError("Error: record is empty.")
        if (self._previous < len(self._record)):
            self._number += 1
            self._record.pop(0)
        return msg


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if ((isinstance(data, int) and not isinstance(data, bool)) or isinstance(data, float)):
            return True
        elif (isinstance(data, list)):
            for element in data:
                if not (isinstance(element, int) or isinstance(element, float)):
                    return False
            return True
        else:
            return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        islist = isinstance(data, list)
        if self.validate(data) is not True:
            raise ValueError("Improper numeric data")
        else:
            if not islist:
                self._record.append(str(data))
            else:
                if islist:
                    for element in data:
                        self._record.append(str(element))
                else:
                    self._record.append(str(data))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if (type(data) is str):
            return True
        elif (type(data) is list and all(isinstance(x, str) for x in data)):
            return True
        else:
            return False

    def ingest(self, data: str | list[str]) -> None:
        islist = isinstance(data, list)
        if (self.validate(data) is not True):
            raise ValueError("Improper text data")
        else:
            if not islist:
                self._record.append(str(data))
            else:
                for element in data:
                    self._record.append(str(element))


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if (isinstance(data, dict)
            and all(isinstance(x, str) for x in data.keys())
            and all(isinstance(x, str) for x in data.values())):
            return True
        elif (isinstance(data, list)
            and all(isinstance(x, dict) for x in data)
            and all(isinstance(x, str) for x in data.keys())
            and all(isinstance(x, str) for x in data.values())):
            return True
        else:
            return False

    def ingest(self, data: dict[str, str]) -> None:
        islist = isinstance(data, list)
        if (self.validate(data) is not True):
            raise ValueError("Improper dict data")
        else:
            if not islist:
                self._record.append(str(data))
            else:
                for element in data:
                    self._record.append(str(element))


print("=== Code Nexus - Data Processor ===")

print("Testing Numeric Processor...")
np = NumericProcessor()
print(f" Trying to validate input '42': {np.validate(42)}")
print(f" Trying to validate input 'Hello': {np.validate('Hello')}")
print(" Test invalid ingestion of string 'foo' without prior validatation:")
try:
    print(f"{np.ingest('foo')}")
except ValueError as e:
    print(f" Got exception: {e}")
print(" Processing data: [1, 2, 3, 4, 5]")
print(f"{np.ingest([1, 2, 3, 4, 5])}")
print("Extracting 3 values...")
for _ in range(3):
    number, result = np.output()
    print(f"Numeric value {number}: {result}")

