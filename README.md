# Math Drill
A simple command-line math drill with an interactive menu for math practice.

---

## Features
- Menu-based interface for choosing math operations
- Choose number range and number of tasks
- Choose integer or decimal mode
- Time tracking per task and total time
- Type `stop` at any time to end the session early
- Detailed result summary with correct/incorrect feedback

---

## Example Output
```
========================================
         Welcome to Math Drill!         
========================================

------------- Menu Options -------------
1. Addition
2. Subtraction
3. Division
4. Multiplication
5. Exit
----------------------------------------
ℹ️ Note: type 'stop' to finish immediately.

Choose operation from menu (1-5): 1

----------------------------------------
             Addition Tasks             
----------------------------------------
Enter number for range: 10
Enter number of tasks: 3
Choose integers or decimals (i/f): i

1. 4 + 4 = 8
2. 0 + 1 = 1
3. 9 + 1 = 9

========================================
              Nice job! 👍               
========================================
Number of correct answers: 2/3 (67%)
Total time: 15s

----------- Detailed Result ------------
1. 4 + 4 = 8 – correct ✅ 9s
2. 0 + 1 = 1 – correct ✅ 3s
3. 9 + 1 = 9 – incorrect ❌ (Answer: 10) 3s

```
---

## Requirements
- **Python 3.10+**
- No external dependencies

---

## Installation
1. Clone the repository:
```bash
git clone https://github.com/michael-caenrich/math-drill.git
```
2. Navigate to the project folder:
```bash
cd math-drill
```

---

## Usage
```bash
python math_drill.py
```

---

## Project Structure
```
📁 math-drill/
├── math_drill.py
├── tests/
│   └── test_math_drill.py
├── requirements-dev.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

## Run Tests
Install dependencies:
```bash
pip install -r requirements-dev.txt
```
  
Run all tests:
```bash
python -m pytest
```
---

## Future Ideas
- Add difficulty levels (easy, medium, hard)
- Store history of every session with score and completion time
- Add a streak counter for consecutive correct answers

## License
[MIT License](LICENSE)

---

## Author
**Pavel Kandrichin**  
GitHub: [michael-caenrich](https://github.com/michael-caenrich)