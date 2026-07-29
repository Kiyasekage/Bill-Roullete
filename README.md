# Bill Roulette

## Overview

Bill Roulette is a fun Python application that randomly chooses one person from a group to pay the bill. Participants enter their names, and the program uses Python's `random` module to ensure a fair and unpredictable selection process.

This project is inspired by the common situation where friends cannot decide who should pay for a meal, coffee, or group activity.

## Features

* Accepts multiple participant names.
* Prevents consecutive duplicate names from being added.
* Stores participant names in a list.
* Randomly selects one participant.
* Displays the selected payer.
* Provides a simple command-line interface.

## Technologies Used

* Python 3
* `random` module

## Project Structure

```text
Bill-Roulette/
│
├── bill_roulette.py
└── README.md
```

## How to Run

1. Ensure Python 3 is installed.
2. Save the program as `bill_roulette.py`.
3. Open a terminal in the project directory.
4. Run the program:

```bash
python bill_roulette.py
```

## Example

### Input

```text
Welcome to the Bill Roulette, where the appointed person will pay the bill!

Rules :
1. names must be unique
2. If identical, use complete names
3. Names that are identical will be counted as one!

How many people are participating? 4

Participant name : Alice
Participant name : Bob
Participant name : Charlie
Participant name : David
```

### Output

```text
Charlie is going to pay for the meal today!
```

Since the selection is random, the output may differ each time the program runs.

## How It Works

1. The program displays the game rules.
2. The user enters the number of participants.
3. The `add_list()` function collects participant names.
4. Each valid name is stored in a list.
5. After all names have been entered, the program uses:

```python
random.choice(names)
```

to randomly select one participant.
6. The selected participant is displayed as the person who will pay the bill.

## Program Flow

```text
Start Program
      ↓
Display Rules
      ↓
Enter Number of Participants
      ↓
Collect Names
      ↓
Store Names in List
      ↓
Randomly Select One Name
      ↓
Display Selected Participant
```

## Concepts Demonstrated

* Functions
* Lists
* User input
* `for` loops
* Conditional statements
* Random selection
* List manipulation
* Command-line applications

## Example Scenario

Participants:

```text
Alice
Bob
Charlie
David
```

Possible result:

```text
Bob is going to pay for the meal today!
```

Each participant has an equal chance of being selected.

## Known Limitation

The current duplicate-checking logic only compares the new name with the most recently entered name:

```python
if name == named:
```

This means:

```text
Alice
Bob
Alice
```

would still allow the second "Alice" to be added.

A more reliable solution would be:

```python
if named not in p_list:
    p_list.append(named)
```

This checks the entire list and prevents any duplicate names from being added.

## Future Improvements

* Prevent all duplicate names automatically.
* Display the probability of each participant being selected.
* Allow multiple rounds without restarting the program.
* Remove the selected participant after each round.
* Create a graphical user interface (GUI).
* Add team-based bill splitting options.

## Author

Created as a Python practice project to demonstrate random selection, list management, user input processing, and basic game logic.
