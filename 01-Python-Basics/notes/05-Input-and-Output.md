# Lesson 05 — Input and Output

## Learning objectives

- Display information with `print()`.
- Receive text from a user with `input()`.
- Store input in variables.
- Convert input text to a number when needed.

## 1. Displaying output

`print()` displays values:

```python
name = "Alex"
hours = 4

print(name)
print("Study hours:", hours)
```

You can display several values by separating them with commas.

## 2. Receiving input

The `input()` function pauses the program and waits for the user to type a response.

```python
name = input("Enter your name: ")
print("Welcome,", name)
```

The value returned by `input()` is a string (text), even if the user types digits.

## 3. Converting input

To use an entered whole number in arithmetic, convert it with `int()`:

```python
age_text = input("Enter your age: ")
age = int(age_text)

print("Next year you will be:", age + 1)
```

For decimal values, use `float()`:

```python
depth_text = input("Enter depth in metres: ")
depth_m = float(depth_text)

print("Depth in centimetres:", depth_m * 100)
```

If the user enters text that cannot be converted to the requested numeric type, Python raises a `ValueError`. You will learn how to handle such errors later.

## 4. Formatted output with f-strings

An f-string lets you place values inside a string:

```python
name = "Alex"
hours = 4

print(f"{name} studied for {hours} hours.")
```

F-strings are often a clear way to produce readable output.

## 5. Complete example

```python
sample_name = input("Enter sample ID: ")
mass_g = float(input("Enter sample mass in grams: "))

print(f"Sample {sample_name} has a mass of {mass_g} g.")
```

Use fictional data when practicing. Real laboratory or operational data should be handled according to the relevant procedures and data-quality requirements.

## Practice

1. Ask the user for their name and display a greeting.
2. Ask for two whole numbers and display their sum. Convert both inputs with `int()`.
3. Ask for a length in metres and display the value in centimetres. Use `float()`.
4. Use an f-string to display a sentence containing at least two variables.

## Further reading

- [Python built-in functions — input and print](https://docs.python.org/3/library/functions.html)
- [Formatted string literals](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)
