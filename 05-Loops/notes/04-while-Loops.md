# 4. while Loops

A `while` loop repeats as long as its condition evaluates to `True`.

## Syntax

```python
while condition:
    # repeated statements
    ...
```

## A counter example

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

The counter changes on every iteration. When it becomes 6, the condition is false and the loop ends.

## Condition-controlled repetition

```python
response = ""

while response != "quit":
    response = input("Enter a value (or quit): ").strip().lower()
    print("You entered:", response)
```

## Avoiding infinite loops

An infinite loop occurs when the termination condition never becomes false and no control statement exits the loop. Before running a `while` loop, identify:

1. The initial state.
2. The condition.
3. The statement that changes the state.
4. The condition that eventually stops repetition.

## Sentinel values

A sentinel is a special value used to signal that input is complete. Make sure the sentinel is checked consistently and is not accidentally processed as ordinary data.

## Practice

Write a loop that repeatedly asks for a positive number until the user enters `0`, then prints how many nonzero entries were received.
