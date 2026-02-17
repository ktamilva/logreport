# Log File Analyzer (Python Beginner Project)

## Overview

This project is a simple Python-based **log analyzer** that reads a log file, processes log entries, and generates a formatted report.

It is designed as a beginner-friendly project to practice:

* File handling
* String parsing
* Conditional logic
* Loops
* Basic reporting
* Modular Python code

---

## Features

* Reads log data from a file
* Counts log entry types:

  * ERROR
  * INFO
  * WARNING
  * OTHER
* Calculates error percentage
* Determines log health status
* Displays results in a formatted table

---

## Project Structure

```
project-folder/
│
├── main.py        # Core log analyzer script
├── table.py       # Table formatting function
├── sample.log     # Example log file
└── README.md      # Project documentation
```

---

## How It Works

1. The program reads the log file line by line.
2. It counts occurrences of log types.
3. Calculates the percentage of errors.
4. Assigns a status level:

   * Low
   * Moderate
   * High
5. Displays results in a table format.

---

## How to Run

### Step 1 — Clone or download the project

```
git clone <repo-url>
```

or download manually.

---

### Step 2 — Run the analyzer

```
python main.py
```

---

## Example Output

```
+----------------------+------------+
| Metric              | Value      |
+----------------------+------------+
| Total log entries   | 20         |
| Total errors        | 3          |
| Total info          | 10         |
| Total warnings      | 5          |
| Total other         | 2          |
| Error percentage    | 15.00%     |
| Log status          | Moderate   |
+----------------------+------------+
```

---

## Learning Goals

This project helps you understand:

* Reading files in Python
* Pattern matching using strings
* Counting logic
* Modular function usage
* Console formatting

---

## Possible Improvements

* Colored terminal output
* CSV report export
* Real-time log monitoring
* CLI arguments support
* Graphical dashboard

---

## Author

Beginner Python learning project.

---

## License

Free to use for learning and experimentation.
