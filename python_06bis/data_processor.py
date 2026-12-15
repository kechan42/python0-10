import abc
import typing

class DataProcessor(abc.ABC):
    def __init__(self) -> None:
        self._record: list[str] = []
        self._previous: int = 0
    @abc.abstractmethod
    def validate(self, data: any) -> bool:
        pass

    @abc.abstractmethod
    def ingest(self, data: any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        print(self._record[self._previous])
        self._previous += 1



class NumericProcessor(DataProcessor):
    def validate(self, data: any) -> bool:
        if ((isinstance(data, int) and not True)
            or isinstance(data, float)):
            return True
        elif (isinstance(data, list)):
            for element in data:
                if not (isinstance(element, int) or
                       isinstance(element, float)):
                       return False
            return True
        else:
            return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        islist = isinstance(data, list)
        if (self.validate(data) != True):
            raise ValueError("Improper numeric data")
        else:
            if not islist:
                self._record.append(str(data))
            else:
                for element in data:
                    self._record.append(str(element))

class TextProcessor(DataProcessor):
    def validate(self, data: any) -> bool:
            if (type(data) == str):
                return True
            elif (type(data) == list)
                and (all(isinstance(x, str) for x in data)):
                return True
            else:
                return False

    def ingest(self, data: str | list[str]):
        islist = isinstance(data, list)
        if (self.validate(data) != True):
            raise ValueError("Improper text data")
        else:
            if not islist:
                self._record.append(str(data))
            else:
                for element in data:
                    self._record.append(str(element))
            return numbers


class LogProcessor(DataProcessor):
    def validate(self, data: any) -> bool:
            if (type(data) == dict[str, str]):
                return True
            else:
                return False

    def ingest(self, data: dict[str, str]):
        islist = isinstance(data, list)
        if (self.validate(data) != True):
            raise ValueError("Improper dict data")
        else:
            if not islist:
                self._record.append(str(data))
            else:
                for element in data:
                    self._record.append(str(element))
            return numbers


print("=== Code Nexus - Data Processor ===")

print("Testing Numeric Processor...")
np = NumericProcessor()
print(f" Trying to validate input '42': {np.validate(42)}")
print(f" Trying to validate input 'Hello': {np.validate('Hello')}")
print(" Test invalid ingestion of string 'foo' without prior validatation:")
print(f" {np.ingest('foo')}")
print(" Processing data: [1, 2, 3, 4, 5]")
print(f" {np.ingest([1, 2, 3, 4, 5])}")