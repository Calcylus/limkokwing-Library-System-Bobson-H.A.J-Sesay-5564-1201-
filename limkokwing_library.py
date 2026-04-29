#!/usr/bin/env python3
"""
Limkokwing Library System - PROG315 Assignment
Pure Python (no FastAPI) - Async + Type hints + Overdue fines
"""

import asyncio
from typing import List, Dict, Any, TypedDict, Optional
from datetime import datetime, timedelta, timezone

class Book(TypedDict):
    id: int
    title: str
    author: str
    category: str
    available: bool
    borrow_date: Optional[str]

class Library:
    LOAN_DAYS = 7
    FINE_PER_DAY = 0.50

    def __init__(self):
        self.books: List[Book] = []
        self.lock = asyncio.Lock()
        self.next_id = 1

    async def add_book(self, title: str, author: str, category: str) -> str:
        if not title.strip() or not author.strip() or not category.strip():
            return "Error: All fields required"
        async with self.lock:
            book: Book = {"id": self.next_id, "title": title.strip(), "author": author.strip(),
                          "category": category.strip(), "available": True, "borrow_date": None}
            self.books.append(book)
            self.next_id += 1
        return f"Book added (ID: {book['id']})"

    async def get_all_books(self) -> List[Book]:
        return self.books

    async def search_books(self, keyword: str, by: str = "title") -> List[Book]:
        k = keyword.lower()
        if by == "author": return [b for b in self.books if k in b["author"].lower()]
        if by == "category": return [b for b in self.books if k in b["category"].lower()]
        return [b for b in self.books if k in b["title"].lower()]

    async def borrow_book(self, book_id: int, user: str = "staff") -> str:
        async with self.lock:
            for book in self.books:
                if book["id"] == book_id:
                    if book["available"]:
                        book["available"] = False
                        book["borrow_date"] = datetime.now(timezone.utc).isoformat()
                        due = (datetime.now(timezone.utc) + timedelta(days=self.LOAN_DAYS)).date().isoformat()
                        return f"[{user}] Borrowed '{book['title']}' (ID:{book_id}) | Due: {due}"
                    return f"[{user}] Book {book_id} already borrowed"
            return f"[{user}] Book {book_id} not found"

    async def return_book(self, book_id: int, user: str = "staff") -> str:
        async with self.lock:
            for book in self.books:
                if book["id"] == book_id:
                    if not book["available"]:
                        fine = 0.0
                        if book.get("borrow_date"):
                            days = (datetime.now(timezone.utc) - datetime.fromisoformat(book["borrow_date"])).days - self.LOAN_DAYS
                            if days > 0: fine = round(days * self.FINE_PER_DAY, 2)
                        book["available"] = True
                        book["borrow_date"] = None
                        return f"[{user}] Returned '{book['title']}' (ID:{book_id}) | Fine: ${fine}" if fine > 0 else f"[{user}] Returned '{book['title']}' (on time)"
                    return f"[{user}] Book {book_id} was not borrowed"
            return f"[{user}] Book {book_id} not found"

    async def get_overdue(self) -> List[Dict[str, Any]]:
        overdue = []
        now = datetime.now(timezone.utc)
        for b in self.books:
            if not b["available"] and b.get("borrow_date"):
                days = (now - datetime.fromisoformat(b["borrow_date"])).days - self.LOAN_DAYS
                if days > 0:
                    overdue.append({"id": b["id"], "title": b["title"], "days": days, "fine": round(days * self.FINE_PER_DAY, 2)})
        return overdue


async def show_books(books: List[Book]):
    if not books: print("No books.\n"); return
    print(f"{'ID':<4} {'Title':<24} {'Author':<15} {'Cat':<9} {'Status':<9} Fine")
    print("-" * 72)
    for b in books:
        status = "Available" if b["available"] else "Borrowed"
        fine = ""
        if not b["available"] and b.get("borrow_date"):
            d = (datetime.now(timezone.utc) - datetime.fromisoformat(b["borrow_date"])).days - Library.LOAN_DAYS
            if d > 0: fine = f"${round(d * Library.FINE_PER_DAY, 2)}"
        print(f"{b['id']:<4} {b['title']:<24} {b['author']:<15} {b['category']:<9} {status:<9} {fine}")
    print()


async def concurrent_demo(lib: Library):
    print("\n=== CONCURRENT DEMO ===")
    lib.books.clear(); lib.next_id = 1
    await lib.add_book("Clean Code", "Robert C. Martin", "Programming")
    await lib.add_book("The Hobbit", "J.R.R. Tolkien", "Fantasy")
    print("Initial:"); await show_books(await lib.get_all_books())
    print("\n--- Staff_A & Staff_B borrow ---")
    r = await asyncio.gather(lib.borrow_book(1,"Staff_A"), lib.borrow_book(2,"Staff_B"))
    print(r[0]); print(r[1])
    print("\n--- Both try same book (only one succeeds) ---")
    r2 = await asyncio.gather(lib.borrow_book(2,"Staff_A"), lib.borrow_book(2,"Staff_B"))
    print(r2[0]); print(r2[1])
    print("\nFinal:"); await show_books(await lib.get_all_books())


async def menu(lib: Library):
    print("LIMKOKWING LIBRARY - PROG315")
    while True:
        print("\n1.Add  2.View  3.Search  4.Borrow  5.Return  6.Overdue  7.Demo  8.Exit")
        c = input("Choice: ").strip()
        if c == "1":
            print(await lib.add_book(input("Title: "), input("Author: "), input("Category: ")))
        elif c == "2": await show_books(await lib.get_all_books())
        elif c == "3":
            await show_books(await lib.search_books(input("Keyword: "), input("By (title/author/category): ") or "title"))
        elif c == "4":
            try: print(await lib.borrow_book(int(input("Book ID: ")), input("User [staff]: ") or "staff"))
            except: print("Invalid ID")
        elif c == "5":
            try: print(await lib.return_book(int(input("Book ID: ")), input("User [staff]: ") or "staff"))
            except: print("Invalid ID")
        elif c == "6":
            ov = await lib.get_overdue()
            print("No overdue." if not ov else "\n".join([f"ID {x['id']}: {x['title']} - {x['days']}d late (${x['fine']})" for x in ov]))
        elif c == "7": await concurrent_demo(lib)
        elif c == "8": break
        else: print("Invalid")


async def main():
    print("LIMKOKWING LIBRARY SYSTEM - PROG315")
    lib = Library()
    await lib.add_book("Clean Code", "Robert C. Martin", "Programming")
    await lib.add_book("The Hobbit", "J.R.R. Tolkien", "Fantasy")
    await menu(lib)

if __name__ == "__main__":
    asyncio.run(main())
