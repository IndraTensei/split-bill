#!/usr/bin/env python3
"""
split-bill — The fun, fair, and fabulous way to split any bill! 🧮💸

A CLI tool that splits restaurant bills, calculates tips, handles tax,
and figures out who owes what — even with shared items and splits.
"""

import argparse
import json
import sys
from dataclasses import dataclass, field
from typing import Optional


# ─── Data Models ───────────────────────────────────────────────────────────────

@dataclass
class Person:
    name: str
    items: list = field(default_factory=list)  # list of (description, amount)

@dataclass
class Bill:
    people: list = field(default_factory=list)
    tip_percent: float = 18.0
    tax_percent: float = 0.0
    shared_items: list = field(default_factory=list)  # list of (description, amount)
    currency: str = "$"


# ─── Core Logic ────────────────────────────────────────────────────────────────

def calculate_bill(bill: Bill) -> dict:
    """Calculate the full bill breakdown."""
    num_people = len(bill.people)
    if num_people == 0:
        return {"error": "No people added to the bill."}

    # Subtotal from individual items
    individual_subtotal = sum(
        amount for person in bill.people for _, amount in person.items
    )

    # Shared items split evenly
    shared_subtotal = sum(amount for _, amount in bill.shared_items)
    shared_per_person = shared_subtotal / num_people

    subtotal = individual_subtotal + shared_subtotal
    tax_amount = subtotal * (bill.tax_percent / 100)
    tip_amount = subtotal * (bill.tip_percent / 100)
    grand_total = subtotal + tax_amount + tip_amount

    # Per-person breakdown
    results = []
    for person in bill.people:
        person_items_total = sum(amount for _, amount in person.items)
        person_subtotal = person_items_total + shared_per_person
        person_tax = person_subtotal * (bill.tax_percent / 100)
        person_tip = person_subtotal * (bill.tip_percent / 100)
        person_total = person_subtotal + person_tax + person_tip

        results.append({
            "name": person.name,
            "items": person.items,
            "items_total": person_items_total,
            "shared_portion": shared_per_person,
            "subtotal": person_subtotal,
            "tax": person_tax,
            "tip": person_tip,
            "total": person_total,
        })

    return {
        "people": results,
        "subtotal": subtotal,
        "tax_amount": tax_amount,
        "tip_amount": tip_amount,
        "grand_total": grand_total,
        "shared_items": bill.shared_items,
        "shared_subtotal": shared_subtotal,
        "shared_per_person": shared_per_person,
        "num_people": num_people,
        "tip_percent": bill.tip_percent,
        "tax_percent": bill.tax_percent,
        "currency": bill.currency,
    }


def parse_bill_json(path: str) -> Bill:
    """Parse a bill from a JSON file."""
    with open(path, "r") as f:
        data = json.load(f)

    bill = Bill(
        tip_percent=data.get("tip_percent", 18.0),
        tax_percent=data.get("tax_percent", 0.0),
        currency=data.get("currency", "$"),
    )

    for item in data.get("shared_items", []):
        bill.shared_items.append((item["description"], item["amount"]))

    for p in data["people"]:
        person = Person(name=p["name"])
        for item in p.get("items", []):
            person.items.append((item["description"], item["amount"]))
        bill.people.append(person)

    return bill


# ─── Display ───────────────────────────────────────────────────────────────────

CURRENCY_SYMBOLS = {
    "USD": "$", "EUR": "€", "GBP": "£", "JPY": "¥",
    "INR": "₹", "KRW": "₩", "CNY": "¥", "CAD": "C$",
    "AUD": "A$", "CHF": "Fr", "BRL": "R$", "MXN": "MX$",
}

def sym(code: str) -> str:
    return CURRENCY_SYMBOLS.get(code, code)


def format_currency(amount: float, currency: str = "$") -> str:
    return f"{currency}{amount:,.2f}"


def display_results(result: dict) -> None:
    """Pretty-print the bill breakdown."""
    c = result["currency"]
    width = 52

    print()
    print("╔" + "═" * width + "╗")
    print("║" + " 🧮  SPLIT-BILL — Fair & Square!".center(width) + "║")
    print("╠" + "═" * width + "╣")

    # Shared items
    if result["shared_items"]:
        print("║" + " 📦 Shared Items (split evenly):".ljust(width) + "║")
        for desc, amt in result["shared_items"]:
            line = f"   • {desc}: {format_currency(amt, c)}"
            print("║" + line.ljust(width) + "║")
        shared_line = f"   Shared subtotal: {format_currency(result['shared_subtotal'], c)}"
        print("║" + shared_line.ljust(width) + "║")
        per_line = f"   Per person ({result['num_people']}): {format_currency(result['shared_per_person'], c)}"
        print("║" + per_line.ljust(width) + "║")
        print("╠" + "═" * width + "╣")

    # Per-person breakdown
    for person in result["people"]:
        header = f" 👤 {person['name']}"
        print("║" + header.ljust(width) + "║")
        print("║" + " " * width + "║")

        if person["items"]:
            for desc, amt in person["items"]:
                line = f"   🍽  {desc}: {format_currency(amt, c)}"
                print("║" + line.ljust(width) + "║")
            items_line = f"   Items total: {format_currency(person['items_total'], c)}"
            print("║" + items_line.ljust(width) + "║")

        if result["shared_items"]:
            shared_p = f"   Shared portion: {format_currency(person['shared_portion'], c)}"
            print("║" + shared_p.ljust(width) + "║")

        sub_line = f"   Subtotal: {format_currency(person['subtotal'], c)}"
        print("║" + sub_line.ljust(width) + "║")
        tax_line = f"   Tax ({result['tax_percent']}%): {format_currency(person['tax'], c)}"
        print("║" + tax_line.ljust(width) + "║")
        tip_line = f"   Tip ({result['tip_percent']}%): {format_currency(person['tip'], c)}"
        print("║" + tip_line.ljust(width) + "║")
        print("║" + "   ─────────────────────────────".ljust(width) + "║")
        total_line = f"   💰 TOTAL: {format_currency(person['total'], c)}"
        print("║" + total_line.ljust(width) + "║")
        print("╠" + "═" * width + "╣")

    # Grand total
    sub = f" Subtotal: {format_currency(result['subtotal'], c)}"
    print("║" + sub.rjust(width) + " ║")
    tax = f" Tax ({result['tax_percent']}%): {format_currency(result['tax_amount'], c)}"
    print("║" + tax.rjust(width) + " ║")
    tip = f" Tip ({result['tip_percent']}%): {format_currency(result['tip_amount'], c)}"
    print("║" + tip.rjust(width) + " ║")
    print("║" + "─" * width + "║")
    grand = f" 🎉 GRAND TOTAL: {format_currency(result['grand_total'], c)}"
    print("║" + grand.rjust(width) + " ║")
    print("╚" + "═" * width + "╝")
    print()


def display_json(result: dict) -> None:
    """Output results as JSON."""
    # Convert tuples to lists for JSON serialization
    out = dict(result)
    out["people"] = [
        {**p, "items": [list(i) for i in p["items"]]}
        for p in result["people"]
    ]
    out["shared_items"] = [list(i) for i in result["shared_items"]]
    print(json.dumps(out, indent=2))


# ─── Interactive Mode ──────────────────────────────────────────────────────────

def interactive_mode(args) -> Bill:
    """Run an interactive session to build a bill."""
    print("\n🧮 Welcome to Split-Bill Interactive Mode!")
    print("─" * 40)

    currency = args.currency or input("Currency symbol [$]: ").strip() or "$"
    tip_input = args.tip or input("Tip percentage [18]: ").strip() or "18"
    tax_input = args.tax or input("Tax percentage [0]: ").strip() or "0"

    try:
        tip_percent = float(tip_input)
    except ValueError:
        tip_percent = 18.0

    try:
        tax_percent = float(tax_input)
    except ValueError:
        tax_percent = 0.0

    bill = Bill(tip_percent=tip_percent, tax_percent=tax_percent, currency=currency)

    # Shared items
    print("\n📦 Any shared items? (e.g., appetizers, bottle of wine)")
    print("   Enter 'done' when finished.")
    while True:
        desc = input("   Item description (or 'done'): ").strip()
        if desc.lower() == "done" or not desc:
            break
        amt_str = input(f"   Amount for '{desc}': ").strip()
        try:
            amt = float(amt_str)
            bill.shared_items.append((desc, amt))
            print(f"   ✅ Added: {desc} — {currency}{amt:,.2f}")
        except ValueError:
            print("   ❌ Invalid amount, skipping.")

    # People and their items
    print("\n👥 Add people and their orders!")
    while True:
        name = input("\n   Person's name (or 'done'): ").strip()
        if name.lower() == "done" or not name:
            break

        person = Person(name=name)
        print(f"   Adding items for {name} (enter 'done' when finished):")
        while True:
            desc = input("     Item description (or 'done'): ").strip()
            if desc.lower() == "done" or not desc:
                break
            amt_str = input(f"     Amount for '{desc}': ").strip()
            try:
                amt = float(amt_str)
                person.items.append((desc, amt))
                print(f"     ✅ Added: {desc} — {currency}{amt:,.2f}")
            except ValueError:
                print("     ❌ Invalid amount, skipping.")

        bill.people.append(person)
        print(f"   👤 {name} added with {len(person.items)} item(s).")

    return bill


# ─── Quick Split Mode ──────────────────────────────────────────────────────────

def quick_split(args) -> Bill:
    """Quick split: divide a total evenly among N people."""
    total = args.quick_split
    num_people = args.people_count
    tip_percent = args.tip or 18.0
    tax_percent = args.tax or 0.0
    currency = args.currency or "$"

    if num_people is None:
        print("Error: --people-count is required for quick split.")
        sys.exit(1)

    bill = Bill(tip_percent=tip_percent, tax_percent=tax_percent, currency=currency)

    # Create generic people
    names = args.names.split(",") if args.names else None
    for i in range(num_people):
        name = names[i].strip() if names and i < len(names) else f"Person {i + 1}"
        # Each person gets a single "share" item
        share = total / num_people
        person = Person(name=name, items=[("Share", share)])
        bill.people.append(person)

    return bill


# ─── Sample JSON Generator ────────────────────────────────────────────────────

def generate_sample_json() -> str:
    """Return a sample JSON bill file content."""
    sample = {
        "currency": "$",
        "tip_percent": 18,
        "tax_percent": 8.5,
        "shared_items": [
            {"description": "Garlic Bread", "amount": 8.99},
            {"description": "Bottle of Wine", "amount": 32.00},
        ],
        "people": [
            {
                "name": "Alice",
                "items": [
                    {"description": "Margherita Pizza", "amount": 16.99},
                    {"description": "Caesar Salad", "amount": 12.50},
                    {"description": "Sparkling Water", "amount": 3.50},
                ],
            },
            {
                "name": "Bob",
                "items": [
                    {"description": "Ribeye Steak", "amount": 28.99},
                    {"description": "Craft Beer", "amount": 7.00},
                ],
            },
            {
                "name": "Charlie",
                "items": [
                    {"description": "Veggie Burger", "amount": 14.99},
                    {"description": "Sweet Potato Fries", "amount": 6.50},
                    {"description": "Iced Tea", "amount": 3.00},
                ],
            },
        ],
    }
    return json.dumps(sample, indent=2)


# ─── CLI Entry Point ───────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        prog="split-bill",
        description="🧮 Split-Bill: The fun, fair, and fabulous way to split any bill!",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""\
Examples:
  # Interactive mode (guided prompts)
  split-bill

  # Quick split: $120 among 4 people
  split-bill --quick-split 120 --people-count 4

  # Quick split with custom names
  split-bill --quick-split 120 --people-count 3 --names "Alice,Bob,Charlie"

  # Load from JSON file
  split-bill --file dinner.json

  # JSON output (for scripting)
  split-bill --file dinner.json --json

  # Generate a sample JSON file
  split-bill --sample > dinner.json

Quick JSON format:
  {
    "currency": "$",
    "tip_percent": 18,
    "tax_percent": 8.5,
    "shared_items": [{"description": "...", "amount": 10.00}],
    "people": [{"name": "Alice", "items": [{"description": "...", "amount": 15.00}]}]
  }
""",
    )

    parser.add_argument(
        "--file", "-f",
        help="Path to a JSON bill file",
    )
    parser.add_argument(
        "--quick-split", "-q",
        type=float,
        help="Quick mode: total amount to split evenly",
    )
    parser.add_argument(
        "--people-count", "-n",
        type=int,
        help="Number of people (required for quick split)",
    )
    parser.add_argument(
        "--names",
        help="Comma-separated names (optional, for quick split)",
    )
    parser.add_argument(
        "--tip", "-t",
        type=float,
        help="Tip percentage (default: 18)",
    )
    parser.add_argument(
        "--tax", "-x",
        type=float,
        help="Tax percentage (default: 0)",
    )
    parser.add_argument(
        "--currency", "-c",
        help="Currency symbol (default: $)",
    )
    parser.add_argument(
        "--json", "-j",
        action="store_true",
        dest="json_output",
        help="Output results as JSON",
    )
    parser.add_argument(
        "--sample", "-s",
        action="store_true",
        help="Print a sample JSON bill file and exit",
    )

    args = parser.parse_args()

    # Sample mode
    if args.sample:
        print(generate_sample_json())
        return

    # Determine mode
    if args.file:
        try:
            bill = parse_bill_json(args.file)
        except (FileNotFoundError, json.JSONDecodeError, KeyError) as e:
            print(f"Error reading bill file: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.quick_split is not None:
        bill = quick_split(args)
    else:
        bill = interactive_mode(args)

    if not bill.people:
        print("No people on the bill! Nothing to split.", file=sys.stderr)
        sys.exit(1)

    # Override tip/tax/currency if provided via CLI
    if args.tip is not None:
        bill.tip_percent = args.tip
    if args.tax is not None:
        bill.tax_percent = args.tax
    if args.currency is not None:
        bill.currency = args.currency

    result = calculate_bill(bill)

    if "error" in result:
        print(f"Error: {result['error']}", file=sys.stderr)
        sys.exit(1)

    if args.json_output:
        display_json(result)
    else:
        display_results(result)


if __name__ == "__main__":
    main()
