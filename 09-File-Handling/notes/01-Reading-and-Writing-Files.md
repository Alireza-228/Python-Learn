# Reading and Writing Files

Use `open()` to work with files. Prefer a context manager (`with`) because it closes the file automatically.

```python
from pathlib import Path
path = Path("notes.txt")
path.write_text("Python file practice\\n", encoding="utf-8")
print(path.read_text(encoding="utf-8"))
```

For larger files, stream line by line:

```python
with path.open("r", encoding="utf-8") as file:
    for line in file:
        print(line.rstrip())
```

Common modes: `r` read, `w` overwrite/create, `a` append, and `x` create only if absent. Be careful: `w` replaces existing content. Use `pathlib.Path` for cross-platform paths. Relative paths depend on the current working directory. Specify the encoding when working with text.

**Practice:** write a text file with three lines, read it back, and count the lines.