# Lesson 03 — Assignment Operators

## 1. Basic assignment

```python
study_hours = 3
sample_count = 20
```

The assignment operator `=` binds the name on the left to the value or result on the right.

## 2. Augmented assignment

| Operator | Similar expression |
|---|---|
| `+=` | `x = x + value` |
| `-=` | `x = x - value` |
| `*=` | `x = x * value` |
| `/=` | `x = x / value` |
| `//=` | `x = x // value` |
| `%=` | `x = x % value` |
| `**=` | `x = x ** value` |

```python
total_samples = 10
total_samples += 5
print(total_samples)  # 15

total_samples -= 2
print(total_samples)  # 13
```

For numbers, augmented assignment generally calculates a new value and rebinds the name. With mutable objects, behavior can involve modifying the object in place; collections are covered in Data Structures.

## Practice

1. Start a variable at 10 and increase it by 4 using `+=`.
2. Reduce the result by 3 using `-=`.
3. Multiply a variable by 2 using `*=`.
4. Rewrite `count = count + 1` using augmented assignment.
5. Explain the difference between `x = 5` and `x += 5`.

## Further reading

- [Augmented assignment statements](https://docs.python.org/3/reference/simple_stmts.html#augmented-assignment-statements)
