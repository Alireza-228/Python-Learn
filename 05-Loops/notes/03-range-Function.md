# 3. The range() Function

`range()` generates a sequence of integers. It is commonly used when you want a loop to repeat a known number of times.

## Forms

- `range(stop)`: starts at 0 and stops before `stop`.
- `range(start, stop)`: starts at `start` and stops before `stop`.
- `range(start, stop, step)`: advances by `step`.

The stop value is **excluded**.

```python
for number in range(5):
    print(number)       # 0, 1, 2, 3, 4

for number in range(2, 6):
    print(number)       # 2, 3, 4, 5

for number in range(10, 0, -2):
    print(number)       # 10, 8, 6, 4, 2
```

## Counting iterations

```python
for trial in range(1, 4):
    print(f"Trial {trial}")
```

## Important details

- `range(0)` produces no values.
- The step cannot be zero.
- A negative step counts downward.
- `range()` represents an integer sequence; it does not directly generate decimal steps.

## Practice

Use `range()` to print the even integers from 2 through 20, inclusive.
