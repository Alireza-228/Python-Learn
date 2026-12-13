# Classes and Objects

A class defines a type; an object is an instance. Attributes store state and methods define behavior.

```python
class Sample:
    def __init__(self, sample_id, value):
        self.sample_id = sample_id
        self.value = value

    def describe(self):
        return f"{self.sample_id}: {self.value}"

sample = Sample("S-101", 12.5)
print(sample.describe())
```

`self` refers to the current instance. `__init__` initializes its state. Instance attributes belong to each object; class attributes are shared through the class unless shadowed. Avoid mutable class attributes when each instance needs its own collection.

Instance methods receive `self`; class methods receive `cls` and use `@classmethod`; static methods have no automatic instance or class argument.

**Practice:** create a class representing a fictional measurement record with an ID, value, and description method.