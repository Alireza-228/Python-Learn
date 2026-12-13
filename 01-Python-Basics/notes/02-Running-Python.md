# Lesson 02 — Running Python Programs

## Learning objectives

- Distinguish the Python interpreter, a code editor, and a terminal.
- Run a Python file from Windows PowerShell.
- Understand the current working directory.
- Recognize common beginner setup errors.

## 1. Three different tools

- **Editor:** where you write and save code.
- **Interpreter:** the Python program that executes your code.
- **Terminal:** where you enter commands to run programs and other tools.

These tools work together, but they are not the same thing.

## 2. Check that Python is available

Open PowerShell and enter:

```powershell
py --version
```

If the Python launcher is not available, try:

```powershell
python --version
```

A version number should be printed. If neither command works, revisit the [setup guide](../../00-Getting-Started/python-setup.md).

## 3. Run a Python file

Create a file named `hello.py`:

```python
print("My first Python program")
```

In PowerShell, move to the directory containing the file with `cd`, then run:

```powershell
py hello.py
```

The terminal should display:

```text
My first Python program
```

## 4. Interactive mode

You can also start Python without creating a file:

```powershell
py
```

At the Python prompt (`>>>`), enter:

```python
2 + 3
print("Testing interactive mode")
```

To leave interactive mode, enter `exit()`.

Interactive mode is useful for quick experiments. Use `.py` files for programs you want to save and run again.

## 5. Common problems

| Problem | What to check |
|---|---|
| `py` is not recognized | Check Python installation and the Python launcher |
| File not found | Check the current directory and exact file name |
| Nothing appears | Check that the file was saved and contains executable code |
| A syntax error appears | Read the line number and inspect punctuation and indentation |

## Practice

1. Run Python's version command.
2. Start interactive mode and calculate `12 * 8`.
3. Create and run a file that prints your own learning message.
4. Change the message, save the file, and run it again.

## Further reading

- [Using the Python interpreter](https://docs.python.org/3/tutorial/interpreter.html)
- [Python setup guide in this repository](../../00-Getting-Started/python-setup.md)
