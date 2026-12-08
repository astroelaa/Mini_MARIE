# MARIE Matrix Calculator

Project 2 for the MARIE Assembly Language course.

## Programs

- `matrix_calculator.mas` implements the required matrix size selection, matrix input, addition, subtraction, repeated menu, invalid-choice handling, and exit.
- `matrix_calculator_bonus.mas` includes all required features and adds matrix multiplication as menu option 4.

Both programs support square matrices of size 2x2 and 3x3. Matrix A and Matrix B remain unchanged when operations are performed. Multiplication uses repeated addition; keep input values between -9 and 9 for the bonus version.

## Run in MARIE.js

1. Open the `.mas` file in a text editor and copy its contents into the MARIE.js editor.
2. Assemble the program.
3. Use Decimal input. ASCII output is recommended for the text-based prompts and matrix values.
4. Enter the matrix size (`2` or `3`), then the elements of A and B in row-major order.
5. Choose an operation from the menu. Choose `3` to exit.

## Included run screenshots

- `matrix_calculator_add_sub.png` shows the base program's 2x2 addition and subtraction results and normal halt.
- `matrix_calculator_bonus_add_mul.png` shows the bonus program's 2x2 addition and multiplication results and normal halt.

For A = `1 2 3 4` and B = `5 6 7 8`, the expected 2x2 results are:

```text
A + B:  6  8
       10 12

A - B: -4 -4
       -4 -4

A x B: 19 22
       43 50
```
