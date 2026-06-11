# 🧮 Split-Bill — Fair & Square!

**The fun, fair, and fabulous way to split any bill!**

Tired of the awkward "who owes what" math after dinner with friends? Split-Bill is a beautiful CLI tool that handles restaurant bill splitting with ease — including tips, tax, shared items, and per-person breakdowns. No more calculator fumbling at the table!

## ✨ Features

- **🎯 Quick Split** — Divide a total evenly among N people in one command
- **📦 Shared Items** — Appetizers, bottles of wine, or group desserts split evenly
- **🍽️ Individual Items** — Each person's orders tracked separately
- **💰 Tip & Tax** — Configurable tip and tax percentages
- **🌍 Multi-Currency** — Supports $, €, £, ¥, ₹, and more
- **📋 JSON Input** — Load complex bills from a JSON file
- **🤖 Interactive Mode** — Guided prompts walk you through everything
- **📤 JSON Output** — Machine-readable output for scripting
- **🎨 Beautiful Terminal UI** — Box-drawing characters and emoji for a delightful experience

## 🚀 Installation

```bash
# Clone the repo
git clone https://github.com/IndraTensei/split-bill.git
cd split-bill

# Make it executable
chmod +x split_bill.py

# Optional: add to your PATH
sudo ln -s "$(pwd)/split_bill.py" /usr/local/bin/split-bill
```

**Requirements:** Python 3.7+ (no external dependencies!)

## 📖 Usage

### Quick Split
The fastest way to split a bill — just provide the total and number of people:

```bash
# Split $120 among 4 people (18% tip, 0% tax)
split-bill --quick-split 120 --people-count 4

# With custom names
split-bill --quick-split 250.50 --people-count 3 --names "Alice,Bob,Charlie"

# With tip and tax
split-bill --quick-split 120 --people-count 4 --tip 20 --tax 8.5
```

### Interactive Mode
No arguments? No problem! Split-Bill guides you through every step:

```bash
split-bill
```

```
🧮 Welcome to Split-Bill Interactive Mode!
────────────────────────────────────────
Currency symbol [$]: $
Tip percentage [18]: 20
Tax percentage [8.5]: 8.5

📦 Any shared items? (e.g., appetizers, bottle of wine)
   Enter 'done' when finished.
   Item description (or 'done'): Garlic Bread
   Amount for 'Garlic Bread': 8.99
   ✅ Added: Garlic Bread — $8.99
   Item description (or 'done'): done

👥 Add people and their orders!
   Person's name (or 'done'): Alice
   Adding items for Alice (enter 'done' when finished):
     Item description (or 'done'): Margherita Pizza
     Amount for 'Margherita Pizza': 16.99
     ✅ Added: Margherita Pizza — $16.99
     Item description (or 'done'): done
   👤 Alice added with 1 item(s).
```

### JSON File Mode
For complex bills, create a JSON file and load it:

```bash
# Generate a sample file first
split-bill --sample > dinner.json

# Edit dinner.json with your actual bill, then:
split-bill --file dinner.json
```

### JSON Output (for scripting)
```bash
split-bill --file dinner.json --json
```

## 📄 JSON Bill Format

```json
{
  "currency": "$",
  "tip_percent": 18,
  "tax_percent": 8.5,
  "shared_items": [
    {"description": "Garlic Bread", "amount": 8.99},
    {"description": "Bottle of Wine", "amount": 32.00}
  ],
  "people": [
    {
      "name": "Alice",
      "items": [
        {"description": "Margherita Pizza", "amount": 16.99},
        {"description": "Caesar Salad", "amount": 12.50}
      ]
    },
    {
      "name": "Bob",
      "items": [
        {"description": "Ribeye Steak", "amount": 28.99},
        {"description": "Craft Beer", "amount": 7.00}
      ]
    }
  ]
}
```

## 🖥️ Sample Output

```
╔══════════════════════════════════════════════════════╗
║        🧮  SPLIT-BILL — Fair & Square!              ║
╠══════════════════════════════════════════════════════╣
║ 📦 Shared Items (split evenly):                      ║
║    • Garlic Bread: $8.99                             ║
║    • Bottle of Wine: $32.00                          ║
║    Shared subtotal: $40.99                           ║
║    Per person (3): $13.66                            ║
╠══════════════════════════════════════════════════════╣
║ 👤 Alice                                             ║
║                                                      ║
║    🍽  Margherita Pizza: $16.99                      ║
║    🍽  Caesar Salad: $12.50                          ║
║    🍽  Sparkling Water: $3.50                        ║
║    Items total: $32.99                               ║
║    Shared portion: $13.66                            ║
║    Subtotal: $46.65                                  ║
║    Tax (8.5%): $3.97                                 ║
║    Tip (18%): $8.40                                  ║
║    ─────────────────────────────                     ║
║    💰 TOTAL: $59.02                                  ║
╠══════════════════════════════════════════════════════╣
║ 👤 Bob                                               ║
║                                                      ║
║    🍽  Ribeye Steak: $28.99                          ║
║    🍽  Craft Beer: $7.00                             ║
║    Items total: $35.99                               ║
║    Shared portion: $13.66                            ║
║    Subtotal: $49.65                                  ║
║    Tax (8.5%): $4.22                                 ║
║    Tip (18%): $8.94                                  ║
║    ─────────────────────────────                     ║
║    💰 TOTAL: $62.81                                  ║
╠══════════════════════════════════════════════════════╣
║                              Subtotal: $125.97       ║
║                         Tax (8.5%): $10.71           ║
║                          Tip (18%): $22.67           ║
║ ──────────────────────────────────────────────────── ║
║                   🎉 GRAND TOTAL: $159.35            ║
╚══════════════════════════════════════════════════════╝
```

## 🛠️ Command Reference

| Flag | Description | Default |
|------|-------------|---------|
| `--quick-split, -q` | Total amount to split evenly | — |
| `--people-count, -n` | Number of people | — |
| `--names` | Comma-separated names | Person 1, 2, ... |
| `--file, -f` | Load bill from JSON file | — |
| `--tip, -t` | Tip percentage | 18 |
| `--tax, -x` | Tax percentage | 0 |
| `--currency, -c` | Currency symbol | $ |
| `--json, -j` | Output as JSON | false |
| `--sample, -s` | Print sample JSON | — |

## 🤝 Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

Ideas for contributions:
- Split by percentage (not just evenly)
- Venmo/PayPal integration
- Receipt photo OCR import
- Web interface
- Export to CSV/PDF

## 📜 License

MIT License — use it, fork it, make it your own!

---

Made with 💸 and good vibes by [IndraTensei](https://github.com/IndraTensei)
