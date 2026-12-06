# Python Programming: OOP, Iterators & JSON Data

**Course:** Python Programming Fundamentals (Savonia University of Applied Sciences, 2025)  
**Tools:** Python, PyCharm, JSON  

---

### Overview
A selection of hands-on Python scripts demonstrating object-oriented programming (OOP), custom iterators, functional programming, and structured JSON file handling.

### Included Scripts

1. **`H2 iterator json.py` – Grant Application Manager (JSON Persistence)**
   * Implements a custom `ApurahaAnomus` class and an iterator (`ApurahaIterator`) for sequential ID generation.
   * Loads existing applications from a UTF-8 encoded `hakemukset.json` file (or initializes an empty list if none exists), collects new user input via CLI, and saves updated records back to JSON.
   * Uses `try/except` blocks for graceful file I/O error handling.

2. **`H1_luokka_ryhmaid.py` – Automated Student Group Allocator**
   * Uses object-oriented design (`Opiskelija` and `RyhmaJakaja` iterator classes) to automatically assign students into 4 groups with a strict maximum capacity of 3 students per group.
   * Stops allocation automatically once all groups reach full capacity and prints a structured group summary.

3. **`H1_lambdafilter.py` – Functional Programming (`lambda`, `filter`, `map`)**
   * Demonstrates concise data transformation using `filter()` with a `lambda` expression to match substrings in a list, and `map()` to convert a list of Celsius temperatures to Fahrenheit.
