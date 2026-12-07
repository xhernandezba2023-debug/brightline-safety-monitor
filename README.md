# AI-Assisted Brightline Crossing Safety Monitor

## About the Project

The idea behind this project is to help monitor railroad
crossings and keep track of equipment malfunctions.

Users can report incidents at different crossings, and the
program stores that information in a database. Based on
the reported incidents, the program updates a safety score,
identifies recurring equipment failures, and provides
maintenance recommendations.

The goal is to help safety personnel identify which
crossings may need more attention.

## Features

- Interactive monitoring dashboard
- Five simulated railroad crossing locations
- Report equipment malfunctions
- Automatically update crossing safety scores
- Store and view previous incidents
- Identify equipment that repeatedly malfunctions
- Display safety alerts
- Generate maintenance recommendations
- Approve or reject recommendations
- Resolve incidents and recover safety scores
- Keep historical records even after incidents are resolved

## How the Program Works

The user submits an event through the dashboard. The
program validates the information and stores it in a
SQLite database.

The risk engine calculates the crossing's safety score,
while the recommendation engine uses previous incidents
to suggest possible maintenance reviews.

The user can then review recommendations and approve
or reject them.

## Project Files

| File | What it does |
|---|---|
| app.py | Displays the user interface |
| database.py | Stores and retrieves information |
| event_processor.py | Processes and validates user inputs |
| risk_engine.py | Calculates safety scores and detects repeated failures |
| recommendation_engine.py | Generates maintenance recommendations |
| tests/ | Contains automated tests |
| docs/ | Contains development logs and validation evidence |

## How to Set Up the Program

Make sure Python and Git are installed on your computer.

### 1. Clone the repository

```bash
git clone https://github.com/xhernandezba2023-debug/brightline-safety-monitor.git 
cd brightline-safety-monitor
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or on macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install the required packages

```bash
python -m pip install -r requirements.txt
```

### 4. Run the program

```bash
python -m streamlit run app.py
```

The dashboard should open in your browser at:

http://localhost:8501

The database is automatically created when the program
starts. No API keys or additional services are required.

## How to Use the Program

Here is an example of an event submission:

| Field | Example |
|---|---|
| Crossing | FTL-001 |
| Equipment ID | SIG-002 |
| Event Type | Communication failure |
| Description | The warning signal failed to communicate. |

After recording the event, the crossing's safety score
will decrease, and the incident will appear in its history.

Users can generate recommendations, approve or reject
them, and mark incidents as resolved.

## Safety Scores

Each crossing starts with a score of 100.

| Event Type | Points Deducted |
|---|---:|
| Signal malfunction | 10 |
| Communication failure | 15 |
| Gate malfunction | 20 |
| Collision reported | 30 |

When an incident is resolved, its penalty is removed
from the safety score, but its historical record is kept.

These scores are simulated and are not actual railroad
safety measurements.

## Testing

To run the automated tests:

```bash
python -m pytest -v
```

| Component | Tests Passed |
|---|---:|
| Database | 9/9 |
| Event processing | 5/5 |
| Risk assessment | 12/12 |
| Recommendations | 6/6 |
| Total | 32/32 |

All 32 automated tests passed during development.
Manual testing was also performed through the dashboard.

## AI Assistance

Throughout this project, I used ChatGPT to assist me with:

- Planning the program and its architecture
- Writing Python and SQL code
- Designing the database
- Developing the user interface
- Debugging errors
- Creating automated tests
- Improving project documentation

I reviewed, implemented, and tested the code throughout
the development process.

I decided to use a rule-based recommendation engine
instead of integrating an external AI model to keep
the program simple and free to test.

## Limitations

- Actual AI implementation is not implemented, but program is ready for integration. 
- Equipment identifiers are manually entered.
- All crossing and equipment data is synthetic. 
- Recommendations require human review.

This project is an academic prototype and is not
affiliated with Brightline.

## Author

Xander Hernandez-Barrios

Florida Atlantic University