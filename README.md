# Menu Looping Utility in Python

[![Python Version](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-square)](LICENSE)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-brightgreen.svg?style=flat-square)](https://github.com/cymriccc/Menu-Looping-Python-/graphs/commit-activity)

A lightweight, robust command-line interface (CLI) pattern designed for persistent console menu navigation, state management, and input validation in Python applications.

---

## Overview

`Menu-Looping-Python-` provides a clean, extensible architectural pattern for terminal-based applications that require continuous user interaction. Built around defensive input handling and loop control, it prevents unexpected crashes from invalid user inputs while maintaining a clean execution flow.

---

## Key Features

* **Persistent Execution Loop**: Keeps the application active until the user explicitly selects the exit route.
* **Defensive Input Sanitization**: Handles non-integer inputs, out-of-bounds options, and unexpected string entries gracefully.
* **Modular Option Handling**: Clean separation of menu logic using control flow structures (`if/elif/else` or `match/case`).
* **Cross-Platform Compatibility**: Compatible with Windows (PowerShell/CMD), macOS, and Linux terminal environments.

---

## Repository Structure

```text
Menu-Looping-Python-/
├── main.py          # Primary entry point & menu looping engine
├── README.md        # Technical documentation
└── .gitignore       # Python tracking exclusions (__pycache__, bytecode)
```

---

## Getting Started

### Prerequisites

* **Python 3.8+** installed on your system.

### Installation & Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/cymriccc/Menu-Looping-Python-.git
   cd Menu-Looping-Python-
   ```

2. **Execute the script:**
   ```bash
   python main.py
   ```

---

## Usage Example

```text
========================================
           SYSTEM MAIN MENU             
========================================
[1] Execute Option One
[2] Execute Option Two
[3] View Configuration
[0] Exit Application
========================================
Select an option [0-3]: 
```

---

## License

Distributed under the **MIT License**. See `LICENSE` for more information.

---

**Author**: [@cymriccc](https://github.com/cymriccc)
