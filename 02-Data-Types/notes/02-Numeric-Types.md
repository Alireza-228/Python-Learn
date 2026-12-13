# Lesson 02 — Numeric Types

Python's main built-in numeric types are `int`, `float`, and `complex`.

## 1. Integers (int)

Integers represent whole numbers without a fractional part.

```python
sample_count = 18
temperature_change = -3
zero_value = 0

print(type(sample_count))
```

Python integers can represent very large whole numbers, limited in practice by available memory.

## 2. Floating-point numbers (float)

Floating-point values represent real-number approximations and are commonly used for measurements and decimal calculations.

```python
depth_m = 125.75
density = 2.65
slope_angle = 32.0

print(type(depth_m))
```

Important: many decimal fractions cannot be represented exactly in binary floating-point. For example, a calculation involving `0.1` and `0.2` may display a tiny rounding difference. Do not assume every decimal calculation is exact.

For financial or exact decimal requirements, Python provides the `decimal` module. For many scientific calculations, floating-point is appropriate when its precision limitations are understood.

## 3. Complex numbers (complex)

Complex numbers have a real and an imaginary component. Python uses `j) for the imaginary unit.

```python
value = 2 + 3j

print(value.real)
print(value.imag)
print(type(value))
```

Complex numbers are useful in some mathematical and engineering applications, but are less common in beginner programs.

## 4. Arithmetic with numeric values

```python
length = 12
width = 5

print(length + width)
print(length - width)
print(length * width)
print(length / width)
print(length // width)
print(length % width)
print(length ** 2)
```

The operators are explained in detail in the Operators section.

## 5. Converting between numeric types

```python
whole_number = int(8.9)
decimal_number = float(8)

print(whole_number)    # 8
print(decimal_number)  # 8.0
```

Converting a float to an integer with `int()` truncates the fractional part; it does not round to the nearest integer.

## Practice

1. Create variables for a sample count, a measured depth, and a complex value.
2. Print the type of each variable.
3. Convert `7.8` to an integer and observe the result.
4. Calculate the rectangular area for a length of 12.5 m and a width of 4 m.
5. Explain why floating-point results may contain small representation differences.

## Further reading

- [Numeric types](https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex)
- [Floating-point arithmetic](https://docs.python.org/3/tutorial/floatingpoint.html)
