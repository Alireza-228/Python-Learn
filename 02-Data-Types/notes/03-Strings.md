# Lesson 03 — Strings

## Learning objectives

- Create strings using quotes.
- Access individual characters using indexes.
- Extract parts of a string using slices.
- Use common string methods.
- Format text with f-strings.

## 1. Creating strings

A string (`str`) is a sequence of Unicode characters.

```python
first_name = "Alex"
course = 'Python'
message = "I'm learning Python"

print(first_name)
print(course)
print(message)
```

Single and double quotes can both create strings. Choose the form that makes the text easiest to read.

For multi-line text, triple quotes can be used:

```python
description = """Python is a programming language.
It is used in many technical fields."""
print(description)
```

## 2. Indexing

String indexes start at zero:

```python
language = "Python"

print(language[0])  # P
print(language[1])  # y
print(language[-1]) # n
```

An index outside the valid range raises an `IndexError`.

## 3. Slicing

A slice selects part of a string. The ending index is excluded.

```python
language = "Python"

print(language[0:2])  # Py
print(language[2:])   # thon
print(language[:3])   # Pyt
```

## 4. Strings are immutable

Strings cannot be changed in place. String methods return new strings.

```python
word = "python"
upper_word = word.upper()

print(word)
print(upper_word)
```

The original value remains unchanged.

## 5. Useful string methods

```python
text = "  Mining Engineering  "

print(text.lower())
print(text.upper())
print(text.strip())
print(text.replace("Mining", "Geological"))
print(text.count("i"))
```

Other useful methods include `find()`, `startswith()`, `endswith()`, and `split()`. Explore them in the official documentation.

## 6. Combining and formatting strings

You can concatenate strings with `+`:

```python
first = "Python"
second = "Learning"
print(first + " " + second)
```

For messages containing variables, f-strings are often clearer:

```python
sample_id = "DH-001"
depth_m = 125.5

print(f"Sample {sample_id} was collected at {depth_m} m.")
```

## Practice

1. Create a string containing your favorite programming language.
2. Print its first and last characters.
3. Extract the first three characters using slicing.
4. Convert a string to uppercase and lowercase.
5. Remove leading and trailing spaces with `strip()`.
6. Use an f-string to display a sample ID and a measured depth.

## Further reading

- [Text sequence type — str](https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str)
- [String methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
