# Lesson 01 — Introduction to Python

## Learning objectives

By the end of this lesson, you should be able to:

- Explain what Python is and what a program does.
- Identify common areas where Python is used.
- Distinguish source code from the output produced by a program.
- Run a first Python instruction using `print()`.
- Recognize that Python executes instructions according to their syntax and order.

## 1. What is programming?

A computer follows instructions. **Programming** is the process of writing those instructions in a language and structure the computer can execute.

A program is a set of instructions that work together to perform a task. For example, a program might calculate the average of laboratory measurements, organize a spreadsheet, or display a report.

A programming language gives us a consistent way to express these instructions.

## 2. What is Python?

Python is a high-level, general-purpose programming language. Its syntax is designed to be readable, and it is used for many kinds of work, including:

- Automation and scripting
- Data analysis and visualization
- Scientific and engineering calculations
- Web development
- Machine learning and artificial intelligence
- Small utilities and larger software applications

Python is a tool, not a substitute for understanding the problem. Good results still require correct assumptions, reliable data, testing, and clear reasoning.

## 3. How does a Python program run?

A typical workflow is:

1. Write instructions in a file whose name ends in `.py`.
2. Run that file with the Python interpreter.
3. Python reads and executes the instructions.
4. The program may display output, create files, calculate values, or perform another task.

For example, a file named `hello.py` can contain:

```python
print("Hello, world!")
```

When the program runs, the output is:

```text
Hello, world!
```

The line inside the Python code is an instruction. The text shown afterward is the program's output.

## 4. Your first Python instruction: print()

The built-in `print()` function displays information.

```python
print("Hello, world!")
print("I am learning Python.")
print(2026)
```

Output:

```text
Hello, world!
I am learning Python.
2026
```

Notice:

- Text is placed inside quotation marks.
- Numbers can be printed without quotation marks.
- Each `print()` call normally displays its output on a new line.
- Parentheses are part of the function call.

Try changing the messages and running the program again.

## 5. Syntax matters

Programming languages have rules called **syntax**. Python code must follow those rules.

For example, this is valid:

```python
print("Python is readable")
```

This example is not valid because the closing parenthesis is missing:

```python
print("Python is readable"
```

Python reports an error instead of silently guessing what you intended. Learning to read errors is a normal part of programming.

## 6. Python in engineering and mining

Python can support engineering work when it is used carefully. Examples include:

- Calculating averages, volumes, slopes, and production indicators
- Cleaning and analyzing exploration or laboratory datasets
- Plotting drill-hole or production data
- Automating repetitive spreadsheet tasks
- Exploring statistical and machine-learning methods

These are later applications. First, build a reliable foundation in programming.

## 7. Practice checklist

Before continuing, make sure you can:

- [ ] Explain programming in your own words.
- [ ] Describe at least three uses of Python.
- [ ] Create and run a simple `.py` file.
- [ ] Use `print()` to display text and numbers.
- [ ] Identify the difference between code and output.

## Key terms

| Term | Meaning |
|---|---|
| Program | A set of instructions that performs a task |
| Programming | Writing and organizing instructions for a computer |
| Programming language | A language used to express computer instructions |
| Python | A high-level, general-purpose programming language |
| Source code | The instructions written by a programmer |
| Interpreter | A program that executes Python code |
| Output | Information produced by a running program |
| Syntax | The rules that define valid code |

## Further reading

- [Official Python documentation](https://docs.python.org/3/)
- [The Python Tutorial](https://docs.python.org/3/tutorial/)

**Next lesson:** Setting up Python and running your first `.py` file.
