# Lesson 03 — elif and Multiple Conditions

## 1. What is elif?

Use `elif` (short for “else if”) when you need to test another condition if earlier conditions were false.

```python
if condition_a:
    ...
elif condition_b:
    ...
else:
    ...
```

Python checks conditions from top to bottom. The first true branch is executed; the remaining branches are skipped.

## 2. Example: classify a score

```python
score = 82

if score >= 90:
    print("Excellent")
elif score >= 75:
    print("Good")
elif score >= 60:
    print("Pass")
else:
    print("Needs improvement")
```

The order matters. Put more specific or higher-threshold conditions first when the ranges overlap.

## 3. Multiple elif branches

You can use as many `elif` branches as needed, but a long chain may become difficult to read. Keep conditions clear and avoid repeating unnecessary checks.

## 4. Example: simple depth category

```python
depth_m = 125

if depth_m < 0:
    print("Invalid negative depth")
elif depth_m == 0:
    print("Zero depth")
elif depth_m < 100:
    print("Shallow interval")
else:
    print("Interval is 100 m or deeper")
```

These categories are illustrative programming examples, not engineering classification standards.

## Practice

1. Write a program that classifies an integer as positive, negative, or zero.
2. Create a score classifier with at least four ranges.
3. Classify a depth as negative, zero, below 100 m, or at least 100 m.
4. Rearrange the branches in your score classifier and explain why order can change the result.

## Further reading

- [if statements](https://docs.python.org/3/tutorial/controlflow.html#if-statements)
