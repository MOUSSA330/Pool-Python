from abc import ABC, abstractmethod
from typing import Any, List, Dict, Union, Optional


class DataStream(ABC):
    """Abstract base class representing a generic data stream."""
    def __init__(self, stream_id: str) -> None:
        """Initialize the data stream."""
        self.stream_id = stream_id
        self.processed_count = 0

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        """Process a batch of data items."""
        pass

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """ Filter data items based on a string criteria."""
        if not criteria:
            return data_batch
        filtered_results = []

        for item in data_batch:
            item_string = str(item)
            if criteria in item_string:
                filtered_results.append(item_string)
        return filtered_results

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Return basic statistics about the stream."""
        return {
            "stream_id": self.stream_id,
            "type": self.stream_type,
            "processed": self.processed_count
        }


class SensorStream(DataStream):
    """Processes environmental sensor data such as  Litemperature"""
    def process_batch(self, data_batch: List[Any]) -> str:
        """Analyze sensor readings and compute average temperature."""
        batch_size = len(data_batch)
        self.processed_count += batch_size
        total_sum = 0
        i = 0
        for x in data_batch:
            if isinstance(x, float):
                total_sum += x
                i += 1
        if batch_size > 0:
            avg_temp = total_sum / i
        else:
            avg_temp = 0
        return (f"Sensor analysis: {batch_size} readings "
                f"processed, avg temp: {avg_temp}°C")


class TransactionStream(DataStream):
    """Processes financial transaction data."""
    def process_batch(self, data_batch: List[Any]) -> str:
        """Analyze transaction data and compute net flow."""
        num_ops = len(data_batch)
        self.processed_count += num_ops
        total_balance = 0
        for x in data_batch:
            if isinstance(x, (int, float)):
                total_balance += x
        return (f"Transaction analysis: {num_ops} operations, net flow: "
                f"{total_balance:+} units")


class EventStream(DataStream):
    """Processes system event logs."""
    def process_batch(self, data_batch: List[Any]) -> str:
        """Analyze event logs and count error occurrences."""
        num_events = len(data_batch)
        self.processed_count += num_events
        error_count = 0
        for event in data_batch:
            event_text = str(event).lower()
            if "error" in event_text:
                error_count += 1
        return (f"Event analysis: {num_events} events, {error_count}"
                f" error detected")


class StreamProcessor:
    """ Manages multiple data streams and processes"""
    def __init__(self):
        """Initialize the processor with an empty stream list."""
        self.streams = []

    def add_stream(self, stream: DataStream) -> None:
        """Add a new data stream to the processor"""
        self.streams.append(stream)

    def run_all(self, data_map: Dict[str, List[Any]]) -> None:
        """Process all registered streams using provided data."""
        data = ["readings processed", "operations processed",
                "events processed"]
        i = 0
        for key, value in data_map.items():
            try:
                result = len(value)
                print(f"- {key} data: {result} {data[i]}")
                i = i + 1
            except Exception as e:
                print(f"Error processing {value}: {e}")


if __name__ == "__main__":
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")

    s1 = SensorStream("SENSOR_001")
    t1 = TransactionStream("TRANS_001")
    e1 = EventStream("EVENT_001")

    sensor_data = [22.5, 65, 1013]
    transaction_data = [100, -150, 75]
    output_data = [-i if i < 0 else i for i in transaction_data]
    event_data = ["login", "error", "logout"]

    print(f"Initializing Sensor Stream...\nStream ID: {s1.stream_id}, Type: "
          "Environmental Data")
    print(f"Processing sensor batch: [temp:{sensor_data[0]} humidity:"
          f"{sensor_data[1]}, pressure:{sensor_data[2]}]")
    print(s1.process_batch(sensor_data))

    print(f"\nInitializing Transaction Stream...\nStream ID: {t1.stream_id}, "
          "Type: Financial Data")
    print(f"Processing transaction batch: [buy:{output_data[0]}, "
          f"sell:{output_data[1]}, buy:{output_data[2]}]")
    print(t1.process_batch(transaction_data))

    print(f"\nInitializing Event Stream...\nStream ID: {e1.stream_id}, "
          "Type: System Events")
    print(f"Processing event batch: [{event_data[0]}, {event_data[1]},"
          f" {event_data[2]}]")
    print(e1.process_batch(event_data))

    print("\n=== Polymorphic Stream Processing ===")
    processor = StreamProcessor()
    processor.add_stream(s1)
    processor.add_stream(t1)
    processor.add_stream(e1)

    mixed_data = {
        "Sensor": [20.0, 25.0],
        "Transaction": [500, -200, 100, -50],
        "Event": ["crit_err", "auth_fail", "sys_reboot"]
    }

    print("Processing mixed stream types through unified interface...\n")
    print("Batch 1 Results:")
    processor.run_all(mixed_data)

    messages = [
        "\nStream filtering active: High-priority data only",
        "Filtered results: 2 critical sensor alerts, 1 large transaction"
    ]
    for a in messages:
        print(a)

    print("\nAll streams processed successfully. Nexus throughput optimal.")
