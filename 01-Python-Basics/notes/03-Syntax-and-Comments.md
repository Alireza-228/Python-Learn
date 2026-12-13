# Lesson 03 — Python Syntax and Comments

## Learning objectives

- Understand statements and basic Python syntax.
- Use comments to explain code.
- Recognize the importance of indentation.
- Identify common syntax mistakes.

## 1. Statements

A statement is an instruction Python can execute.

```python
print("First statement")
print("Second statement")
```

Python normally executes statements in order, from top to bottom.

## 2. Comments

A comment is text for people reading the program. Python ignores a comment when executing code.

Use `#` for a single-line comment:

```python
# Display a welcome message
print("Welcome to Python")
```

Comments should explain intent or important reasoning. Avoid comments that merely repeat an obvious line.

## 3. Indentation

Indentation means spaces at the beginning of a line. Python uses indentation to group statements in blocks. You will study blocks in detail with conditional statements and loops.

```python
if 5 > 2:
    print("Five is greater than two")
```

The indented line belongs to the `if` block. Inconsistent indentation can cause an error or change the program's meaning.

Use four spaces per indentation level, which is the common Python style.

## 4. Case sensitivity

Python names are case-sensitive:

```python
name = "Sara"
Name = "Reza"

print(name)
print(Name)
```

These are two different variable names.

## 5. Common syntax mistakes

- Missing quotation marks around text
- Missing closing parentheses or brackets
- Misspelling a keyword or function name
- Incorrect indentation
- Using a character that looks similar but is not the expected symbol

Example of valid code:

```python
print("Correct syntax")
```

## Practice

1. Add a comment above a `print()` statement.
2. Write two statements and observe their execution order.
3. Create two differently capitalized names and print both.
4. Intentionally remove a closing quotation mark, run the file, and read the error. Then fix it.

## Further reading

- [An informal introduction to Python](https://docs.python.org/3/tutorial/introduction.html)
- [PEP 8 — Style Guide for Python Code](https://peps.python.org/pep-0008/)
