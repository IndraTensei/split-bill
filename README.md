# Split-Bill -- Fair and Square!

**The fair and simple way to split any bill!**

Tired of the awkward "who owes what" math after dinner with friends? Split-Bill is a clean CLI tool that handles restaurant bill splitting with ease -- including tips, tax, shared items, discounts, and per-person breakdowns. No more calculator fumbling at the table!

## Features

- **Quick Split** -- Divide a total evenly among N people in one command
- **Shared Items** -- Appetizers, bottles of wine, or group desserts split evenly
- **Individual Items** -- Each person's orders tracked separately
- **Discounts** -- Apply fixed amount or percentage discounts before tip/tax
- **Tip and Tax** -- Configurable tip and tax percentages
- **Multi-Currency** -- Supports $, EUR, GBP, YEN, INR, and more
- **JSON Input** -- Load complex bills from a JSON file
- **Interactive Mode** -- Guided prompts walk you through everything
- **JSON Output** -- Machine-readable output for scripting
- **CSV Export** -- Export bill breakdown to CSV for record-keeping
- **Rounding** -- Round final amounts to avoid small change issues
- **Clean Terminal UI** -- Box-drawing characters for a clear display

## Installation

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

## Usage

### Quick Split

The fastest way to split a bill -- just provide the total and number of people:

```bash
# Split $120 among 4 people (18% tip, 0% tax)
split-bill --quick-split 120 --people-count 4

# With custom names
split-bill --quick-split 250.50 --people-count 3 --names "Alice,Bob,Charlie"

# With tip and tax
split-bill --quick-split 120 --people-count 4 --tip 20 --tax 8.5

# With discount
split-bill --quick-split 120 --people-count 4 --discount-amount 10

# With discount percentage
split-bill --quick-split 120 --people-count 4 --discount-percent 15

# Round amounts to avoid small change
split-bill --quick-split 120 --people-count 4 --round
```

### Interactive Mode

No arguments? No problem! Split-Bill guides you through every step:

```bash
split-bill
```

### JSON File Mode

For complex bills, create a JSON file and load it:

```bash
# Generate a sample file first
split-bill --sample > dinner.json

# Edit dinner.json with your actual bill, then:
split-bill --file dinner.json

# Apply discount from CLI
split-bill --file dinner.json --discount-percent 10

# Export to CSV
split-bill --file dinner.json --csv output.csv
```

### JSON Output (for scripting)

```bash
split-bill --file dinner.json --json
```

## JSON Bill Format

```json
{
  "currency": "$",
  "tip_percent": 18,
  "tax_percent": 8.5,
  "discount_amount": 10.0,
  "discount_percent": 0.0,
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
    }
  ]
}
```

## Sample Output

```
====================================================
              SPLIT-BILL -- Fair & Square!
====================================================
 Shared Items (split evenly):
   * Garlic Bread: $8.99
   * Bottle of Wine: $32.00
   Shared subtotal: $40.99
   Per person (3): $13.66
====================================================
 Alice
 
   Margherita Pizza: $16.99
   Caesar Salad: $12.50
   Sparkling Water: $3.50
   Items total: $32.99
   Shared portion: $13.66
   Subtotal: $46.65
   Tax (8.5%): $3.97
   Tip (18%): $8.40
   -----------
   TOTAL: $59.02
====================================================
                              Subtotal: $125.97
                         Tax (8.5%): $10.71
                          Tip (18%): $22.67
 ---------------------------------------------------
                   GRAND TOTAL: $159.35
====================================================
```

## Command Reference

| Flag | Description | Default |
|------|-------------|---------|
| `--quick-split, -q` | Total amount to split evenly | -- |
| `--people-count, -n` | Number of people | -- |
| `--names` | Comma-separated names | Person 1, 2, ... |
| `--file, -f` | Load bill from JSON file | -- |
| `--tip, -t` | Tip percentage | 18 |
| `--tax, -x` | Tax percentage | 0 |
| `--discount-amount, -d` | Fixed discount amount | 0 |
| `--discount-percent, -p` | Discount percentage | 0 |
| `--currency, -c` | Currency symbol | $ |
| `--json, -j` | Output as JSON | false |
| `--csv` | Export to CSV file | -- |
| `--round, -r` | Round final amounts | false |
| `--sample, -s` | Print sample JSON | -- |

## Contributing

Contributions are welcome! Here's how:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

Ideas for contributions:
- Venmo/PayPal integration
- Receipt photo OCR import
- Web interface
- Export to PDF
- Split by custom ratios

## License

MIT License -- use it, fork it, make it your own!

---

Made with practicality and good intentions by [IndraTensei](https://github.com/IndraTensei)
