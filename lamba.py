# You can place this in a Python file, e.g., aoc_day1_lambda.py

# Advent of Code 2023 Day 1 test input (example from the problem description)
test_input = """1abc2
pqr3stu8vwx
a1b2c3d4e5f
treb7uchet"""

# Lambda function as requested
get_and_log_test_input = lambda: (print(test_input), test_input)[1]

def sum_calibration_values(input_text):
    total = 0
    for line in input_text.strip().split('\n'):
        digits = [c for c in line if c.isdigit()]
        if digits:
            value = int(digits[0] + digits[-1])
            total += value
    return total

# Additional test cases matching the style of Advent of Code Day 1

extra_tests = [
    ("abc123xyz", 13),      # first: 1, last: 3 -> 13
    ("7abc8def9", 79),      # first: 7, last: 9 -> 79
    ("no_digits_here", 0),  # no digits, should be ignored or return 0
    ("5", 55),              # only one digit, first and last are the same -> 55
    ("a2b3c4d5e", 25),      # first: 2, last: 5 -> 25
    ("x9y8z7", 97),         # first: 9, last: 7 -> 97
]

def run_extra_tests():
    print("Running extra tests:")
    for line, expected in extra_tests:
        result = sum_calibration_values(line)
        print(f"Input: {line!r} | Expected: {expected} | Got: {result}")

# Example usage with test_input
if __name__ == "__main__":
    print("Sum of calibration values:", sum_calibration_values(test_input))
    run_extra_tests()