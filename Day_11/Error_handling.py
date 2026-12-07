# Day 11 - Error Handling: divide two numbers without crashing
# What it does: asks for two numbers and divides them, but handles the two
# things that can go wrong instead of crashing — a non-number input, and
# dividing by zero.
# New concept: try / except — try the risky code, and if a specific error
# happens, run the matching except block instead of stopping the program.

try:
    # int() will raise ValueError if the user types letters instead of a number,
    # e.g. int("abc") fails. That is why these two lines sit inside try.
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))

    # Division itself can fail too: num1 / 0 raises ZeroDivisionError.
    result = num1 / num2
    print(result)

except ValueError:
    # Runs ONLY when int() fails — the user typed something that is not an integer.
    print("Please enter valid integers.")

except ZeroDivisionError:
    # Runs ONLY when the second number is 0 — division by zero is not allowed.
    print("Cannot divide by zero.")

# Why two except blocks, not one bare `except:`?
# Each error gets its own clear message, so the user knows WHAT went wrong.
# (Compare Auto_voice.py, where listen_command() uses a bare except — it
# catches everything but cannot say which error actually happened.)
