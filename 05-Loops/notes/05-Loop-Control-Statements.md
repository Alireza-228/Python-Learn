# 5. break, continue, and pass

Python provides statements that change the normal flow of a loop.

## break

`break` immediately exits the nearest enclosing loop.

```python
for number in range(1, 10):
    if number == 4:
        break
    print(number)
```

Only 1, 2, and 3 are printed.

## continue

`continue` skips the rest of the current iteration and moves to the next one.

```python
for number in range(1, 6):
    if number == 3:
        continue
    print(number)
```

The value 3 is skipped.

## pass

`pass` does nothing. It is a placeholder used when Python requires a statement syntactically.

```python
for number in range(3):
    if number == 1:
        pass  # placeholder for future logic
    print(number)
```

Unlike `continue`, `pass` does not skip the remaining statements in the iteration.

## Loop else clause

A loop may have an `else` clause. It runs if the loop finishes normally, but not if it exits through `break`.

```python
for value in [2, 4, 6]:
    if value < 0:
        print("Negative value found")
        break
else:
    print("No negative values found")
```

## Practice

Search a list for a target value. Use `break` when it is found and a loop `else` clause to report that it was not found.
