# Setting Up Python

This guide explains the basic tools needed to begin learning Python on a Windows computer.

## 1. Install Python 3

1. Visit the [official Python downloads page](https://www.python.org/downloads/).
2. Download a current stable Python 3 release for Windows.
3. Run the installer.
4. On the first installer screen, enable **Add Python to PATH** if that option is shown.
5. Complete the installation.

Use the official Python website rather than unofficial download mirrors.

## 2. Verify the installation

Open Command Prompt or PowerShell and run:

```powershell
py --version
```

If the Python launcher is unavailable, try:

```powershell
python --version
```

A version number should appear. If Windows opens the Microsoft Store or reports that the command is not found, review the installation and PATH settings.

## 3. Choose an editor

You can begin with a basic editor, IDLE (included with many Python installations), or Visual Studio Code.

- [Visual Studio Code](https://code.visualstudio.com/)
- [Python extension for VS Code](https://marketplace.visualstudio.com/items?itemName=ms-python.python)

An editor helps you write code; the Python interpreter runs it.

## 4. Create and run your first file

1. Create a folder for practice, such as `Python-Practice`.
2. Inside it, create a file named `hello.py`.
3. Add this code:

```python
print("Hello, world!")
```

4. Save the file.
5. Open a terminal in that folder and run:

```powershell
py hello.py
```

Expected output:

```text
Hello, world!
```

## 5. Important habits

- Save files with the `.py` extension.
- Use clear file and variable names.
- Run small pieces of code frequently.
- Read error messages carefully.
- Keep practice files separate from downloaded installers.
- Never commit passwords, API keys, or other secrets to GitHub.

## Official references

- [Python downloads](https://www.python.org/downloads/)
- [Python documentation](https://docs.python.org/3/)
- [VS Code Python tutorial](https://code.visualstudio.com/docs/python/python-tutorial)
