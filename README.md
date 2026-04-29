# Limkokwing University Library API

A basic digital library management system built for Limkokwing University as part of the PROG315 Object-Oriented Programming 2 assignment.

## Features

- **Search Books** by title, author, or category
- **Borrow & Return** books with due date tracking
- **Overdue Tracking** with automatic fine calculation ($0.50/day after 7 days)
- **Concurrent Access** - Multiple staff can use the system simultaneously (async/await + Lock)
- **Type Annotations** - Full type hints using TypedDict for code quality
- **Interactive CLI** - User-friendly menu for staff with limited technical knowledge

## Technology Stack

- Python 3.10+
- asyncio (for concurrent operations)
- TypedDict (for type safety)

## Installation & Usage

### Option 1: Run the Interactive CLI (Recommended)

```bash
python limkokwing_library_cli.py
```

This will start an interactive menu where you can:
1. Add new books
2. View all books
3. Search books
4. Borrow books
5. Return books
6. Check overdue items and fines
7. Run concurrent multi-user demo
8. Exit

### Option 2: Run the Concurrent Demo Directly

The concurrent demo shows how multiple staff members (Staff_A and Staff_B) can borrow/return books simultaneously without race conditions.

## API Endpoints (Simulated)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /books | List all books or search by keyword |
| POST | /books | Add a new book |
| POST | /borrow | Borrow a book (sets due date) |
| POST | /return | Return a book (calculates fine if overdue) |
| GET | /overdue | List all overdue books with fines |

## Project Structure

```
limkokwing-library-api/
├── limkokwing_library_cli.py    # Main application
├── README.md                     # This file
└── .gitignore                    # Git ignore rules
```

## Assignment Context

This project was developed as an individual assignment for:
- **Course**: PROG315 - Object-Oriented Programming 2
- **Institution**: Limkokwing University of Creative Technology, Sierra Leone
- **Semester**: 04 (March 2026 - July 2026)
- **Weight**: 10% of final grade

## Learning Outcomes Demonstrated

- Asynchronous programming with `async/await`
- Thread-safe concurrent operations using `asyncio.Lock`
- Type annotations with `TypedDict`
- RESTful API design principles
- Business logic implementation (due dates, fines)
- User-friendly interface design for non-technical users

## Author

[Your Name] - PROG315 Student

## License

This project is created for educational purposes as part of a university assignment.

---

**Note**: This is a simulation of a RESTful API using pure Python. For a production version, consider wrapping this logic in FastAPI or Flask with a proper database backend.