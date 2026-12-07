
- Established the Python virtual environment.
- Installed Streamlit and Pytest.
- Verified SQLite availability.
- Created the project folder structure.

## Database Development

- Established a persistent SQLite database connection.
- Designed three relational tables: crossings, events,
  and recommendations.
- Established pending review as the default
  recommendation status.
- Selected dynamic safety score calculation to avoid
  storing outdated scores.

### Known Limitations
- Actual AI implementation is not implemented, but program is ready for integration. 
- Duplicate event detection is not yet implemented.
- Equipment identifiers are manually entered.
- All crossing and equipment data is synthetic. 

### Validation

- Database table verification: Passed.
- Synthetic data insertion: Passed.
- Crossing data retrieval: Passed.
- Duplicate crossing prevention: Passed. 

### Validation Evidence

### Test 1 - Communication Failure
- Crossing tested: FTL-001
- Equipment ID: SIG-002
- Event type: Communication failure
- Initial score: 100
- Expected score: 85
- Observed score: 85
- Result: Passed

The dashboard successfully processed the submitted event
and automatically recalculated the crossing safety score. 

### Test 2 - Recurring Signal Malfunction

- Crossing: MIA-001
- Equipment: SIG-001
- Event type: Signal malfunction
- Number of events: 2
- Expected score: 80
- Actual score: 80
- Risk classification: Needs attention
- Recurring failure count: 2
- Result: Passed
 
  Automated Recommendation Engine

| Test | Expected Result | Status |
|---|---|---|
| Recurring signal failures | Maintenance review | Passed |
| Communication failure | Communication system review | Passed|
| No recorded incidents | Routine monitoring | Passed |
| Invalid crossing ID | ValueError returned | Passed |
| Dashboard integration | Recommendations displayed | Passed |


### Test 3- Incident Resolution

| Test | Expected Result | Status |
|---|---|---|
| Resolve incident | Status changes to Resolved | Passed |
| Score recovery | FTL-001 increases from 85 to 100 | Passed |
| Historical preservation | Resolved event remains stored | Passed |
| Confirmation control | Cannot resolve without confirmation | Passed|
| Data persistence | Resolved status retained after restart | Passed  |

### Automated Testing
| Component | Tests | Passed | Failed |
|---|---:|---:|---:|
| Database | 9 | 9 | 0 |
| Event processing | 5 | 5 | 0 |
| Risk assessment | 12 | 12 | 0 |
| Recommendations | 6 | 6 | 0 |
| Total | 32 | 32 | 0 |

Result: All 32 automated tests passed.

Tests were conducted using isolated temporary SQLite
databases to protect existing demonstration data.

### Design Change - Access Controls

User authentication and role-based access controls
were deferred because the prototype operates locally in a single-user environment. 

 ## AI Assistance

ChatGPT assisted with code generation, debugging, SQL implementation, verification commands, test planning.
The developer reviews, executes, and validates the code. 