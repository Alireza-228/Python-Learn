# Lesson 01 — Introduction to Data Types

## Learning objectives

- Explain what a data type describes.
- Recognize common built-in Python types.
- Use `type()` to inspect a value's type.
- Understand the difference between a value and the name referring to it.

## 1. What is a data type?

A data type describes the kind of value an object represents and the operations that are meaningful for it.

For example, a person's age is commonly represented by an integer, a measured distance may be represented by a floating-point number, and a person's name is represented by text.

Python is dynamically typed: you do not normally declare a variable's type in advance. The object assigned to a name has a type, and the name can later be assigned to an object of another type.

## 2. Common built-in types

| Type | Example | Typical use |
|---|---|---|
| `int` | `25` | Whole numbers |
| `float` | `3.14` | Numbers with a fractional part |
| `complex` | `2 + 3j` | Complex numbers |
| `str` | `"Python"` | Text |
| `bool` | `True` | Logical truth values |
| `NoneType` | `None` | Absence of a value |

Python also has collection types such as lists, tuples, sets, and dictionaries. They are covered in the Data Structures section.

## 3. Checking a type with type()

Use the built-in `type()` function:

```python
age = 22
distance = 12.5
course = "Python"
is_learning = True

print(type(age))
print(type(distance))
print(type(course))
print(type(is_learning))
```

The output identifies the type of each object.

## 4. Values and variable names

A variable name refers to an object. Assigning a different value can make the same name refer to an object of a different type:

```python
measurement = 10
print(type(measurement))

measurement = "not recorded"
print(type(measurement))
```

This flexibility is useful, but meaningful names and consistent data handling make programs easier to understand.

## Practice

1. Create one value of type `int`, `float`, `str`, and `bool`.
2. Print each value and its type.
3. Assign an integer to a name, then assign text to the same name. Check its type after each assignment.
4. Explain why a measured depth such as 125.75 is usually represented differently from a sample count such as 12.

## Further reading

- [Python built-in types](https://docs.python.org/3/library/stdtypes.html)
- [Built-in type() function](https://docs.python.org/3/library/functions.html#type)
