"""A small object-oriented example."""
from dataclasses import dataclass

@dataclass
class Sample:
    sample_id: str
    value: float

    def describe(self) -> str:
        return f"{self.sample_id}: {self.value:.2f}"

class SampleRegister:
    def __init__(self):
        self.samples: list[Sample] = []

    def add(self, sample: Sample) -> None:
        if any(item.sample_id == sample.sample_id for item in self.samples):
            raise ValueError("Duplicate sample ID")
        self.samples.append(sample)

    def mean_value(self) -> float:
        if not self.samples:
            raise ValueError("Register is empty")
        return sum(item.value for item in self.samples) / len(self.samples)

if __name__ == "__main__":
    register = SampleRegister()
    register.add(Sample("S-01", 12.5))
    register.add(Sample("S-02", 14.0))
    print(register.mean_value())
