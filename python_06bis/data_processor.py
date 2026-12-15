import abc
import typing

class DataProcessor(abc.ABC):
    record = []
    def validate(self, data: any) -> bool:
        pass

    def ingest(self, data: any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        for element in self.ingest():



class NumericProcessor(DataProcessor):
    def validate(self, data: any) -> bool:
        if (isinstance(data, int)
            or isinstance(data, float)):
            return True
        elif (isinstance(data, list)):
            for element in data:
                if not (isinstance(element, int) or
                       isinstance(element, float)):
                       break
            return True
        else:
            return False

    def ingest(self, data: int | float | list[int | float]) -> list[str]:
        rec = []
        islist = isinstance(data, list)
        try:
            if (self.validate(data) != True):
                raise ValueError("Improper Numeric Data")
            else:
                if not islist:
                    numbers.append(str(data))
                else:
                    for element in data:
                        numbers.append(str(element))
                return numbers
        except ValueError as e:
            print(f"Got exception: {e}")


class TextProcessor(DataProcessor):
    def validate(self, data: any) -> bool:
            if (type(data) == str or type(data) == list[str]):
                return True
            else:
                return False

    def ingest(self, data: str | list[str]):
        words = []
        islist = isinstance(data, list)
        try:
            if (self.validate(data) != True):
                raise ValueError("Improper Numeric Data")
            else:
                if not islist:
                    numbers.append(data)
                else:
                    for element in data:
                        numbers.append(element)
                return words
        except ValueError as e:
            print(f"Got exception: {e}")


class LogProcessor(DataProcessor):
    def validate(self, data: any) -> bool:
            if (type(data) == dict[str, str]):
                return True
            else:
                return False

    def ingest(self, data: dict[str, str]):
        pass


print("=== Code Nexus - Data Processor ===")

print("Testing Numeric Processor...")
np = NumericProcessor()
print(f" Trying to validate input '42': {np.validate(42)}")
print(f" Trying to validate input 'Hello': {np.validate('Hello')}")
print(" Test invalid ingestion of string 'foo' without prior validatation:")
print(f" {np.ingest('foo')}")
print(" Processing data: [1, 2, 3, 4, 5]")
print(f" {np.ingest([1, 2, 3, 4, 5])}")