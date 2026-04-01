# FizzBuzz Version 2 (Rule Engine)

A flexible version of the classic FizzBuzz problem where rules are loaded from a file instead of being hardcoded in Python.

This turns FizzBuzz into a small rule engine that can be extended just by editing a text file.

---

## Features

- File-based rule system (no hardcoding rules)
- Supports multiple rule types:
  - mod (divisible by)
  - contains (digit appears in number)
  - sum (sum of digits equals value)
  - gt (greater than)
  - lt (less than)
- Multiple rules can match and combine outputs
- Simple CLI input loop

---

## How to run

```bash
python main.py rules.txt

Rule file format (IMPORTANT)
Each rule must be exactly 4 lines in a row:
rule name
logic type
value
output string
⚠️ Critical formatting rule
There must be NO blank lines between rules.
The parser depends on strict line grouping,
so empty lines will break the rule structure.

Correct example rules file

Fizz
mod
3
Fizz
Buzz
mod
5
Buzz
God
mod
7
God
Boom
gt
50
Boom
Zap
contains
7
Zap
Hex
sum
10
Hex

How it works
The program reads every line from the file
Groups lines into sets of 4
Converts each group into a rule object
Tests each number against all rules
If a rule matches, its output is added to the result
If nothing matches, the number is returned
Rule types
mod
Triggers when number is divisible by value
contains
Triggers when number contains the digit
sum
Triggers when sum of digits equals value
gt
Triggers when number is greater than value
lt
Triggers when number is less than value
