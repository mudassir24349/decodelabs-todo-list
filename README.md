# To-Do List CLI — Project 1 (DecodeLabs Python Programming Internship, Batch 2026)

A command-line To-Do List application built as Project 1 of the DecodeLabs
Industrial Training Kit. The goal of this project was to master storing and
managing multiple items in a single data structure (a list) before moving on
to more advanced data management.

## Features

- **Add tasks** — with empty-input and duplicate-task validation
- **View tasks** — numbered list using `enumerate()`
- **Delete tasks** — remove a task by name, with handling for a missing task
- **Input validation** — menu choices are validated with try/except so the
  program never crashes on bad input
- **Persistence** — tasks are saved to `task.json` on exit and automatically
  reloaded the next time the program runs, including handling for a missing
  or corrupted save file

## How to Run

```bash
python todo.py
```

You'll see a menu:

```
========== To_Do List ==========
1. Add Task
2. View Task
3. Delete Task
4. Exit
```

Enter the number for the action you want, and follow the prompts.

## Screenshots

**Adding tasks:**
![Add tasks](screenshots/01-add-tasks.png)
![Add more tasks](screenshots/02-add-more-tasks.png)

**Viewing the list:**
![View tasks](screenshots/03-view-tasks.png)

**Deleting a task:**
![Delete task](screenshots/04-delete-task.png)

**Exiting the program:**
![Exit](screenshots/05-exit.png)

## What I Learned

- Storing multiple items in a single variable using Python lists
- The Input → Process → Output (IPO) model that underlies backend systems
- Using `enumerate()` instead of manual indexing for cleaner iteration
- Structuring code into separate functions (`add_task`, `view_task`,
  `delete_task`) instead of one large script
- Why data in memory (RAM) is volatile, and how to achieve persistence by
  serializing data to disk with `json.dump()` / `json.load()`
- Handling edge cases: empty input, duplicate tasks, missing files, and
  corrupted JSON

## Project Structure

```
todo-list-project1/
├── todo.py         # main application
├── README.md        # this file
└── .gitignore        # excludes task.json (runtime data) and cache files
```

## Author

Python Programming Industrial Training — DecodeLabs, Batch 2026
