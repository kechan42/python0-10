import abc
from typing import Any


class DataProcessor(abc.ABC):
    def __init__(self) -> None:
        self._record: list[str] = []
        self._number: int = 0

    @abc.abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abc.abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if len(self._record) == 0:
            raise ValueError("Error: record is empty.")
        rank: int = self._number
        item: str = self._record.pop(0)
        self._number += 1
        return (rank, item)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if ((isinstance(data, int) and not isinstance(data, bool))
                or isinstance(data, float)):
            return True
        elif (isinstance(data, list)):
            for element in data:
                if (not isinstance(element, (int, float))
                        or (isinstance(element, bool))):
                    return False
            return True
        else:
            return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        entries = data if isinstance(data, list) else [data]
        for element in entries:
            self._record.append(str(element))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        elif (isinstance(data, list)
                and all(isinstance(x, str) for x in data)):
            return True
        else:
            return False

    def ingest(self, data: str | list[str]) -> None:
        if (not self.validate(data)):
            raise ValueError("Improper text data")
        entries = data if isinstance(data, list) else [data]
        for element in entries:
            self._record.append(str(element))


class LogProcessor(DataProcessor):
    def islog(self, data: Any) -> bool:
        if (isinstance(data, dict)
            and all(isinstance(a, str) for a in data.keys())
            and all(isinstance(b, str) for b in data.values())
            and 'log_level' in data
                and 'log_message' in data):
            return True
        else:
            return False

    def validate(self, data: Any) -> bool:
        if isinstance(data, list) and len(data) > 0:
            return all(self.islog(element) for element in data)
        else:
            return self.islog(data)

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper dict data")
        entries = data if isinstance(data, list) else [data]
        for element in entries:
            msg = f"{element['log_level']}: {element['log_message']}"
            self._record.append(msg)


def main() -> None:
    print("=== Code Nexus - Data Processor ===")

    print("Testing Numeric Processor...")
    np = NumericProcessor()
    print(f" Trying to validate input '42': {np.validate(42)}")
    print(f" Trying to validate input 'Hello': {np.validate('Hello')}")
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        np.ingest('foo')
    except ValueError as e:
        print(f" Got exception: {e}")
    print(" Processing data: [1, 2, 3, 4, 5]")
    np.ingest([1, 2, 3, 4, 5])
    print(" Extracting 3 values...")
    for _ in range(3):
        number, result = np.output()
        print(f" Numeric value {number}: {result}")
    print()

    print("Testing Text Processor...")
    tp = TextProcessor()
    print(f" Trying to validate input '42': {tp.validate(42)}")
    print(" Processing data: ['Hello', 'Nexus', 'World']")
    tp.ingest(['Hello', 'Nexus', 'World'])
    print(" Extracting 1 value...")
    number, result = tp.output()
    print(f" Text value {number}: {result}")
    print()

    print("Testing Log Processor...")
    lp = LogProcessor()
    print(f" Trying to validate input 'Hello': {lp.validate('Hello')}")
    print(" Processing data: [{'log_level': 'NOTICE', 'log_message': ", end='')
    print("'Connection to server'}, {'log_level': 'ERROR', ", end='')
    print("'log_message': 'Unauthorized access!!'}]")
    lp.ingest([{'log_level': 'NOTICE', 'log_message': 'Connection to server'},
               {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}])
    print(" Extracting 2 values...")
    for _ in range(2):
        number, result = lp.output()
        print(f" Log entry {number}: {result}")
    print()


if __name__ == "__main__":
    main()
