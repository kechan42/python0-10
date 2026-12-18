import abc
from typing import Any, Protocol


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


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self.processors:
            if proc.remaining() == 0:
                continue
            else:
                output: list[tuple[int, str]] = []
                for _ in range(min(nb, proc.remaining())):
                    output.append(proc.output())
                plugin.process_output(output)


class JSONOutput():
    def process_output(self, data: list[tuple[int, str]]) -> None:
        output: list[str] = []
        print("JSON Output:")
        for rank, value in data:
            output.append(f'"item_{rank}": "{value}"')
        combined_output = ", ".join(output)
        print("{" + combined_output + "}")


class CSVOutput():
    def process_output(self, data: list[tuple[int, str]]) -> None:
        output: list[str] = []
        print("CSV Output:")
        for rank, value in data:
            output.append(value)
        combined_output = ",".join(output)
        print(combined_output)


batch = [
    'Hello world',
    [3.14, -1, 2.71],
    [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'},
     {'log_level': 'INFO', 'log_message': 'User wil is connected'}],
    42,
    ['Hi', 'five'],
]

batch2 = [
    21, ['I love AI', 'LLMs are wonderful', 'Stay healthy'],
    [{'log_level': 'ERROR', 'log_message': '500 server crash'},
     {'log_level': 'NOTICE', 'log_message': 'Certificate expires in 10 days'}],
    [32, 42, 64, 84, 128, 168], 'World hello'
]


print("=== Code Nexus - Data Pipeline ===\n")
print("Initialize Data Stream...\n")
ds = DataStream()
np = NumericProcessor()
tp = TextProcessor()
lp = LogProcessor()
csv = CSVOutput()
json = JSONOutput()
ds.print_processors_stats()
print()
print("Registering Processors\n")
ds.register_processor(np)
ds.register_processor(tp)
ds.register_processor(lp)
print(f"Send first batch of data on stream: {batch}")
ds.process_stream(batch)
print()
ds.print_processors_stats()
print()
print("Send 3 processed data from each processor to a CSV plugin:")
ds.output_pipeline(3, csv)
print()
ds.print_processors_stats()
print()
print(f"Send another batch of data: {batch2}")
ds.process_stream(batch2)
ds.print_processors_stats()
print()
print("Send 5 processed data from each processor to a JSON plugin:")
ds.output_pipeline(5, json)
print()
ds.print_processors_stats()
