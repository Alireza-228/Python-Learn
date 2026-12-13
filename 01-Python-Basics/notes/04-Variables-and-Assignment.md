# Lesson 04 — Variables and Assignment

## Learning objectives

- Explain what a variable name refers to.
- Assign values to names.
- Follow basic naming conventions.
- Update a variable and use its current value.

## 1. What is a variable?

A variable is a name that refers to an object (a value) in a Python program. Assignment creates or rebinds that name.

```python
age = 22
name = "Alex"

print(age)
print(name)
```

The equals sign (`=`) is the assignment operator. It assigns the value on its right to the name on its left. It does not mean “is equal to” in the mathematical sense.

## 2. Updating a variable

```python
score = 10
print(score)

score = 15
print(score)
```

Output:

```text
10
15
```

The second assignment makes `score` refer to the new value.

## 3. Using a variable in an expression

```python
length = 12
width = 5
area = length * width

print(area)
```

Output:

```text
60
```

Giving meaningful names to values makes calculations easier to understand.

## 4. Naming rules

A variable name:

- Can contain letters, digits, and underscores.
- Cannot begin with a digit.
- Cannot contain spaces.
- Cannot be a Python keyword.
- Is case-sensitive.

Examples:

```python
student_name = "Mina"
sample_count = 24
depth_m = 125.5
```

Use descriptive names and the `snake_case` style for ordinary variables.

Avoid vague names such as `x1` or `thing` when a meaningful name is possible.

## 5. Multiple assignment

Python allows more than one name to be assigned in one statement:

```python
x, y = 10, 20
print(x)
print(y)
```

You can also assign the same value to multiple names:

```python
first = second = 0
```

Use these forms only when they make the code clearer.

## 6. A practical engineering example

```python
drill_hole_length_m = 150
sample_interval_m = 1.5
number_of_intervals = drill_hole_length_m / sample_interval_m

print(number_of_intervals)
```

This is a simple arithmetic illustration, not a substitute for checking real sampling procedures or field data.

## Practice

1. Create variables for a city, a study subject, and a number of study hours.
2. Calculate the area of a rectangle using two variables.
3. Assign a value to a variable, update it, and print it both times.
4. Correct these invalid names: `2depth`, `student name`, `class`.

## Further reading

- [Python tutorial — first steps towards programming](https://docs.python.org/3/tutorial/introduction.html#first-steps-towards-programming)
