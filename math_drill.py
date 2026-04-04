"""
A simple math drill for addition, subtraction, multiplication, and division practice
with menu and time tracking for each task.
"""

import os
import random
import time
from dataclasses import dataclass, field


# --- Constants ---
OPERATIONS = {
    "addition": "+",
    "subtraction": "-",
    "multiplication": "×",
    "division": "÷"
}

MENU = {
    "1": "addition",
    "2": "subtraction",
    "3": "division",
    "4": "multiplication",
    "5": "exit"
         }
# --- Dataclass ---
@dataclass
class Results:
    """Store answers, timing, and score for a completed drill session."""

    answers: list[int | float] = field(default_factory=list)
    user_answers: list[int | float] = field(default_factory=list)
    full_answers: list[str] = field(default_factory=list)
    times: list[int] = field(default_factory=list)
    correct: int = 0
    incorrect: int = 0


# --- Display ---
def clear_screen() -> None:
    """Clear terminal for better readability."""
    os.system("cls" if os.name == "nt" else "clear")


def print_banner(text: str, border: str = "=", color: int = 95) -> None:
    """Print stylish colored banner with centered text and borders."""
    border_line = border * 40
    math_headers_colors = {
        "Addition Tasks": 92,
        "Subtraction Tasks": 94,
        "Division Tasks": 96,
        "Multiplication Tasks": 93
    }

    color = math_headers_colors.get(text, color)
    print(f"\n\033[{color}m{border_line}\n{text.center(40)}\n{border_line}\033[0m")


def print_header(text: str, border: str = "-", color: int = 97) -> None:
    """Print colored header."""
    num_letters = len(text)
    left_border = border * ((38 - num_letters) // 2)
    right_border = border * ((38 - num_letters + 1) // 2)
    print(f"\n\033[{color}m{left_border} {text} {right_border}\033[0m")


def print_menu() -> None:
    """Print the math drill menu."""
    for key, operation in MENU.items():
        print(f"{key}. {operation.capitalize()}")


def get_total_time(times: list[int]) -> None:
    """Print total time in seconds or minutes + seconds."""
    total_time = sum(times)

    if total_time >= 60:
        minutes = int(total_time // 60)
        seconds = int(total_time % 60)
        print(f"Total time: {minutes}m {seconds}s")
    else:
        print(f"Total time: {total_time}s")


def print_result(results: Results) -> None:
    """Print final results with score feedback."""
    completed_tasks = len(results.answers)

    if completed_tasks == 0:
        print("ℹ️ No tasks completed.")
        return

    percent = round((results.correct / completed_tasks) * 100)

    score_messages = {
        "high": ["Excellent job 🏆", "Amazing result 🎉", "Wow! All correct 🎇"],
        "mid": ["Nice job! 👍", "Good result! 🚀", "Keep it up! 👏"],
        "low": ["Practice makes perfect!", "It's good!", "Don't give up!"]
    }

    if percent == 100:
        msg = random.choice(score_messages["high"])
        color = 92
    elif percent >= 50:
        msg = random.choice(score_messages["mid"])
        color = 93
    else:
        msg = random.choice(score_messages["low"])
        color = 33
    clear_screen()

    print_banner(msg, "=", color)
    print(f"Number of correct answers: {results.correct}/{completed_tasks} ({percent}%)")
    get_total_time(results.times)

    print_header("Detailed Result", color = 90)
    for i, (answer, user_answer, full_answer, task_time) in enumerate(
        zip(
            results.answers,
            results.user_answers,
            results.full_answers,
            results.times
        ), 1
    ):

        if answer == user_answer:
            print(f"{i}. {full_answer} – correct ✅ {task_time}s")
        else:
            print(f"{i}. {full_answer} – incorrect ❌ (Answer: {answer}) {task_time}s")


# --- Input ---
def get_num_tasks() -> int:
    """Prompt user to choose number of operation tasks."""
    while True:
        try:
            num_tasks = int(input("Enter number of tasks: "))
            if num_tasks > 0:
                return num_tasks
            print("⚠️ Invalid input. Enter a number > 0.")
        except ValueError:
            print("⚠️ Invalid input. Enter a number > 0.")


def get_range() -> int:
    """Prompt user to choose the number range."""
    while True:
        try:
            num_range = int(input("Enter number for range: "))
            if num_range > 0:
                return num_range
            print("⚠️ Invalid input. Enter a number > 0.")
        except ValueError:
            print("⚠️ Invalid input. Enter a number > 0.")


def get_number_type(math_sign: str) -> bool:
    """Return True for decimals, False for integers."""
    if math_sign == "÷":
        print("ℹ️ Division operation always uses decimals.")
        return True

    while True:
        choice = input("Choose integers or decimals (i/f): ").strip().lower()
        if choice == "f":
            return True
        elif choice == "i":
            return False
        else:
            print("\n⚠️ Invalid input. Enter 'i' (integers) or 'f' (floats).")


# --- Logic ---
def get_random_pair(num_range: int, math_sign: str, use_float: bool = False) -> tuple[int, int] | tuple[float, float]:
    """Generate a random pair of numbers (int or float)."""
    if use_float:
        a = round(random.uniform(0, num_range), 1)
        b = round(random.uniform(0, num_range), 1)
    else:
        a = random.randint(0, num_range)
        b = random.randint(0, num_range)

    if math_sign == "÷" and b == 0:
        if use_float:
            b = round(random.uniform(0.1, num_range), 1)
        else:
            b = random.randint(1, num_range)

    return a, b


def calculate(a: int | float, b: int | float, math_sign: str, use_float: bool) -> int | float:
    """Calculate and return the result of two numbers based on the math sign."""
    if math_sign == "+":
        result = a + b
    elif math_sign == "-":
        result = a - b
    elif math_sign == "×":
        result = a * b
    elif math_sign == "÷":
        result = a / b
    else:
        raise ValueError(f"Unknown math sign: {math_sign}")

    return round(result, 1) if use_float or math_sign == "÷" else result


def get_result(num_range: int, num_tasks: int, math_sign: str, use_float: bool = False) -> Results:
    """Run tasks for the chosen operation and return results."""
    results = Results()

    for i in range(1, num_tasks + 1):
        start = time.time()
        a, b = get_random_pair(num_range, math_sign, use_float)
        answer = calculate(a, b, math_sign, use_float)
        if i == 1:
            print()

        while True:
            try:
                raw = input(f"{i}. {a} {math_sign} {b} = ").strip()

                if raw.lower() == "stop":
                    return results

                user_answer = round(float(raw), 1) if use_float else int(raw)
                elapsed = round(time.time() - start)
                results.times.append(elapsed)

                full_answer = f"{a} {math_sign} {b} = {str(user_answer)}"
                break
            except ValueError:
                print("\n⚠️ Invalid input. Enter a number.")

        results.answers.append(answer)
        results.user_answers.append(user_answer)
        results.full_answers.append(full_answer)

        if user_answer == answer:
            results.correct += 1
        else:
            results.incorrect += 1

    return results


# --- Runner ---
def run_operation(operation: str) -> None:
    """Run the main math drill loop with menu navigation."""
    if operation in OPERATIONS:
        print_banner(f"{operation.capitalize()} Tasks", "-")

        num_range = get_range()
        num_tasks = get_num_tasks()
        math_sign = OPERATIONS[operation]
        use_float = get_number_type(math_sign)
        clear_screen()

        results = get_result(num_range, num_tasks, math_sign, use_float)
        print_result(results)


# --- Main ---
def run_math_drill() -> None:
    """Run the math drill."""
    print_banner("Welcome to Math Drill!", "=")

    while True:
        print_header("Menu Options", "-", 90)
        print_menu()
        print("-" * 40)
        print("ℹ️ Note: type 'stop' to finish immediately.")
        try:
            choice = input("\nChoose operation from menu (1-5): ")
            clear_screen()

            if choice == "5":
                print("\nGoodbye! 👋")
                return
            elif choice in MENU:
                run_operation(MENU[choice])
            else:
                print("⚠️ Number is out of range. Please enter number (1-5).")
        except ValueError:
            print("⚠️ Invalid value. Please enter number (1-5).")

        while True:
            confirm = input("\nContinue? (y/n): ").strip().lower()

            if confirm == "y":
                clear_screen()
                break
            elif confirm == "n":
                return
            else:
                print("⚠️ Wrong input. Enter 'y' (yes) or 'n' (no).")


if __name__ == "__main__":
    run_math_drill()