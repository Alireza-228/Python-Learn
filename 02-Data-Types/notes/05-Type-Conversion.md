# Lesson 05 — Type Conversion

## Learning objectives

- Explain why type conversion is sometimes necessary.
- Convert values with `int()`, `float()`, and `str()`.
- Recognize conversion errors.
- Distinguish explicit conversion from automatic behavior in expressions.

## 1. Why convert types?

Data often arrives in a different type from the one needed for a calculation. For example, `input()` returns a string. If a user enters `12`, Python receives the text `"12"`, not the integer `12`.

```python
entered_value = input("Enter a whole number: ")
number = int(entered_value)

print(number + 5)
```

## 2. Common conversion functions

```python
integer_value = int("42")
float_value = float("3.75")
text_value = str(250)

print(integer_value, type(integer_value))
print(float_value, type(float_value))
print(text_value, type(text_value))
```

Other useful conversions include:

```python
print(float(7))
print(int(7.9))
print(str(True))
```

Remember: `int(7.9)` produces `7`; it truncates rather than rounding.

## 3. Invalid conversions

A string that does not represent a valid integer cannot be converted with `int()`:

```python
# This raises ValueError:
# number = int("twelve")
```

Likewise, not every string can be converted to a float. Later, in the error-handling section, you will learn how to handle invalid input safely.

## 4. Conversion and arithmetic

This does not perform numeric addition:

```python
print("12" + "5")
```

It joins two strings and displays `125`.

Convert the values first if you intend arithmetic:

```python
print(int("12") + int("5"))
```

## Practice

1. Convert the string `"150"` to an integer.
2. Convert the string `"2.75"` to a float.
3. Convert the integer `2026` to a string.
4. Ask the user for two numbers and print their sum.
5. Predict the result of `"8" + "2"` and compare it with `int("8") + int("2")`.
6. Try converting `"hello"` to an integer. Read the error message and explain why it occurs.

## Further reading

- [Built-in functions](https://docs.python.org/3/library/functions.html)
- [Input and output tutorial](https://docs.python.org/3/tutorial/inputoutput.html)
