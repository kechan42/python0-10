import abc
from typing import Any


class DataProcessor(abc.ABC):
    def __init__(self) -> None:
        self._record: list[str] = []
        self._number: int = 0
        self._name: str = ""
        self._total: int = 0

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

    def remaining(self) -> int:
        return len(self._record)

    def get_name(self) -> str:
        return self._name

    def get_total(self) -> int:
        return self._total

    def set_name(self, new_name: str) -> None:
        self._name = new_name


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self._name = "Numeric Processor"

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
            self._total += 1


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self._name = "Text Processor"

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
            self._total += 1


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self._name = "Log Processor"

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
        if isinstance(data, list):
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
            self._total += 1


class DataStream():
    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            handled: bool = False
            for proc in self.processors:
                if proc.validate(element) and not handled:
                    proc.ingest(element)
                    handled = True
                    break
            if not handled:
                print(f"DataStream error - Can't process element"
                      f" in stream: {element}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self.processors:
            print("No processor found, no data")
        else:
            for proc in self.processors:
                print(f"{proc.get_name()}: total {proc.get_total()}"
                      f" items processed, remaining"
                      f" {proc.remaining()} on processor")


batch = [
    'Hello world',
    [3.14, -1, 2.71],
    [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'},
     {'log_level': 'INFO', 'log_message': 'User wil is connected'}],
    42,
    ['Hi', 'five'],
]

print("=== Code Nexus - Data Stream ===")
print()
print("Initialize Data Stream...")
ds = DataStream()
ds.print_processors_stats()
print()
print("Registering Numeric Processor")
np = NumericProcessor()
ds.register_processor(np)
print()
print(f"Send first batch of data on stream: {batch}")
ds.process_stream(batch)
ds.print_processors_stats()
print()

print("Registering other data processors")
tp = TextProcessor()
lp = LogProcessor()
ds.register_processor(tp)
ds.register_processor(lp)
print("Send the same batch again")
ds.process_stream(batch)
ds.print_processors_stats()
print()

print("Consume some elements from the data processors: "
      "Numeric 3, Text 2, Log 1")
for _ in range(3):
    np.output()
for _ in range(2):
    tp.output()
lp.output()
ds.print_processors_stats()
