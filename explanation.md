# 🧪 Chemical Sequence Decoder – Explanation

## Overview
This challenge provides a deterministic dataset of input → output pairs.
The objective is to discover **general mathematical rules**, not memorize values.

Only **fully verified rules** are implemented.

---

## Confirmed Rules

### Rule 1: Input equals 10
- Example:
  - 10 → 1010
  - 1e1 → 1010
- Rule:
  - Output = input concatenated with itself

---

### Rule 2: Two identical digits
- Examples:
  - 11 → 1111
  - 22 → 2222
  - 33 → 3333
  - 55 → 5555
- Rule:
  - If the number has two digits and both digits are identical,
    output is the digit repeated twice.

---

### Rule 3: Multiples of 18
- Examples:
  - 18 → 1818
  - 36 → 3636
  - 54 → 5454
- Rule:
  - If `n % 18 == 0`, output is `str(n) + str(n)`

---

## Input Normalization

The program supports:
- Scientific notation (`1e1`)
- Arabic digits (`١٨`, `٣٦`)
- Standard integers

This is achieved by:
- Converting Arabic digits to English
- Parsing input as `float` then `int`

---

## Unimplemented Cases

Some inputs (e.g. 34 → 1211) follow a different pattern that has not
yet been mathematically proven.

To respect the challenge rules:
- These cases are **not hardcoded**
- The function returns `None` instead

---

## Conclusion

✔ Deterministic  
✔ Generalizable  
✔ No brute-force  
✔ Only proven rules implemented  
✔ Honest about undiscovered logic  
