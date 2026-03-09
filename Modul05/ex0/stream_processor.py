from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    """
    Abstract base class that defines the blueprint for all data processors.
    """
    @abstractmethod
    def process(self, data: Any) -> str:
        """
        Processes the input data and returns a summarized string result.
        """
        pass

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """
        Validates the input data to ensure it meets the processor's requ ..
        """
        pass

    def format_output(self, result: str) -> str:
        """
        Wraps the result in a standardized output format.
        """
        return f"Outout: {result}"


class NumericProcessor(DataProcessor):
    """
    Processor for numerical lists. Calculates statistics like sum and average.
    """
    def validate(self, data: Any) -> bool:
        """
        checks if data is non empty list containing only integers or floats."
        """
        return (
            isinstance(data, list)
            and len(data) > 0
            and all(isinstance(x, (int, float))for x in data)
              )

    def process(self, data: Any) -> str:
        """Calculates count, sum, and average for the provided numeric list."""
        if self.validate(data):
            count = len(data)
            total = sum(data)
            avg = total / count

            return f"Processed {count} numeric values, sum={total}, avg={avg}"
        else:
            return "Invalid numeric data"


class TextProcessor(DataProcessor):
    """
    Processor for string data. Analyzes character and word counts.
    """
    def validate(self, data: Any) -> bool:
        """Ensures the input is a non-empty string"""
        return (
            isinstance(data, str)
            and len(data.strip()) > 0
        )

    def process(self, data: Any) -> str:
        """Counts the number of characters and words in the input string."""
        if self.validate(data):
            char_count = len(data)
            word_count = len(data.split())

            return (
                f"Processed text: {char_count} characters, {word_count} words")
        else:
            return "Invalid string data"


class LogProcessor(DataProcessor):
    """
    Processor for system log entries. Parses levels and formats alerts.
    """
    def validate(self, data: Any) -> bool:
        """
        Checks if the string starts with a valid log level and contains a colon
        """
        if not isinstance(data, str):
            return False
        if ":" not in data:
            return False

        list_log = ["ERROR", "INFO", "WARNING", "DEBUG"]
        return any(data.startswith(a) for a in list_log)

    def process(self, data: Any) -> str:
        """Parses the log level and message, tagging errors as [ALERT]."""
        if not self.validate(data):
            return "Error"

        level, message = data.split(":", 1)
        level = level.strip()
        message = message.strip()

        if level == "ERROR":
            info = "[ALERT]"
        else:
            info = "[INFO]"

        return f"{info} {level} detected: {message}"


if __name__ == "__main__":
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")

    procs = [
        (NumericProcessor(), "Numeric data", [1, 2, 3, 4, 5], "Numeric "),
        (TextProcessor(),  "Text data", "Hello Nexus World", "Text "),
        (LogProcessor(), "Log entry", "ERROR: Connection timeout", "Log")
    ]

    for proc, messge, data, name in procs:
        print(f"Initializing {name} Processor...")
        print(f"Processing data: {repr(data)}")
        if proc.validate(data):
            print(f"Validation: {messge} Verified")
            result = proc.process(data)
            print(proc.format_output(result))
        print()

    print("\n=== Polymorphic Processing Demo ===")
    print("Processing multiple data types through same interface...")
    mixed_data = [
        (NumericProcessor(), [1, 2, 3]),
        (TextProcessor(), "Hello, World"),
        (LogProcessor(), "INFO: level detected System ready")
    ]

    i = 1
    for proc, data in mixed_data:
        if proc.validate(data):
            print(f"Result {i}: {proc.process(data)}")
            i = i + 1

    print("\nFoundation systems online. Nexus ready for advanced streams.")
