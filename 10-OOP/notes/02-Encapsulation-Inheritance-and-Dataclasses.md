# Encapsulation, Inheritance, Composition, and Dataclasses

## Encapsulation
A leading underscore (for example, `_value`) is a convention indicating an implementation detail. Properties allow controlled access.

```python
class Measurement:
    def __init__(self, value):
        self.value = value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        if new_value < 0:
            raise ValueError("value cannot be negative")
        self._value = new_value
```

This validation is illustrative; real measurement rules depend on the quantity and domain.

## Inheritance and composition
Inheritance models an "is-a" relationship. Composition builds an object using other objects and is often more flexible than deep inheritance hierarchies.

## Dataclasses
For classes mainly storing data, `dataclasses` can generate methods such as `__init__` and `__repr__`.

```python
from dataclasses import dataclass
@dataclass
class Sample:
    sample_id: str
    value: float
```

**Practice:** create a dataclass for a sample and a separate class that summarizes a collection of samples.