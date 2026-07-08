Personal Budget Tracker

A simple command-line Personal Budget Tracker built with Python to help users record, organize, and monitor their income and expenses. The application stores transactions in a JSON file, making it easy to manage financial records and track spending over time.

Features

* Add income and expense transactions
* Categorize transactions (e.g., Food, Travel, Entertainment)
* Automatically record the date and time of each transaction
* Store data in a JSON file for persistence
* View transaction history
* Calculate and display the current balance
* Simple and user-friendly command-line interface

Technologies Used

* Python
* JSON

Sample Data

```json
[
    {
        "amount": 1000.0,
        "category": "food",
        "date": "2026-07-06 08:30:53.481786"
    },
    {
        "amount": -200.0,
        "category": "fun",
        "date": "2026-07-06 08:31:54.237128"
    },
    {
        "amount": 200.0,
        "category": "fun",
        "date": "2026-07-08 07:50:24.534817"
    },
    {
        "amount": 400.0,
        "category": "travel",
        "date": "2026-07-08 07:50:41.139675"
    }
]
```

Getting Started

1. Clone this repository.
2. Navigate to the project directory.
3. Run the application:

```bash
python main.py
```

4. Follow the on-screen prompts to add transactions and manage your budget.

Future Improvements

* Monthly spending reports
* Budget limits and overspending alerts
* Data visualization with charts
* Export transactions to CSV or Excel
* Search and filter transactions by category or date
* Graphical user interface (GUI)

Author:
Developed by Gabrielle Mordaunt.
