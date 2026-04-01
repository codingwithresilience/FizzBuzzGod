"""
FizzBuzzGod - Rule Engine

Simple rule based engine built in Python.
Instead of hardcoding logic, it reads 
rules from a text file where each rule
is defined in four lines:

    1. rule name
    2. logic type
    3. value
    4. output string

The program evaluates user input against 
all rules and combines any matching outputs.
If no rules match, it returns the original 
number.

This design separates data (rules file) from 
logic (Python code), making it easy
to extend or modify behavior without
changing the program itself.

Coding With Resilience
https://codingwithresilience.wordpress.com
Contact: ironresilience91@gmail.com
"""

import sys

def read_rules(fname):
    
    # read the file line by line and strip any whitespace
    # store it in list lines
    lines = []
    with open(fname, "r") as file:
        for line in file:
            line = line.strip()
            if line:  # <-- FIX: ignore empty lines
                lines.append(line)
    
    # put the lines into rules we can reference
    rules = []
    i = 0
    while i + 3 < len(lines):
        rule = {
            "name": lines[i],
            "type": lines[i+1],
            "value": lines[i+2],
            "output": lines[i+3]
        }
        rules.append(rule)
        i += 4

    return rules
    
def sum_digits(num):
    return sum(int(d) for d in str(abs(num)))

def do_operation(num, rules):
    result = ""
    for rule in rules:
        if rule["type"] == "mod":
            if num % int(rule["value"]) == 0:
                result += rule["output"]
        elif rule["type"] == "contains":
            if str(rule["value"]) in str(num):
                result += rule["output"]
        elif rule["type"] == "sum":
            if sum_digits(num) == int(rule["value"]):
                result += rule["output"]
        elif rule["type"] == "gt":
            if num > int(rule["value"]):
                result += rule["output"]
        elif rule["type"] == "lt":
            if num < int(rule["value"]):
                result += rule["output"]

    return result or str(num)

def main():
    if len(sys.argv) < 2:
        print(f"Usage: python {sys.argv[0]} <rules_file>")
        sys.exit(1)

    filename = sys.argv[1]

    try:
        rules = read_rules(filename)
    except FileNotFoundError:
        print(f"File not found: {filename}")
        sys.exit(1)

    print(f"Loaded rules from {filename}")
    print("Enter numbers (q to quit)\n")

    while True:
        inp = input("> ").lower().strip()

        if inp == "q":
            break

        try:
            num = int(inp)
            print(do_operation(num, rules))
        except ValueError:
            print("Enter a valid number")


if __name__ == "__main__":
    main()
