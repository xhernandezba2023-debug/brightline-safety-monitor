
- Established the Python virtual environment.
- Installed Streamlit and Pytest.
- Verified SQLite availability.
- Created the project folder structure.

## Iteration 2 - Database Development

- Established a persistent SQLite database connection.
- Designed three relational tables: crossings, events,
  and recommendations.
- Used foreign keys to maintain data integrity.
- Established pending review as the default
  recommendation status.
- Selected dynamic safety score calculation to avoid
  storing outdated scores.
 
### AI Assistance

ChatGPT assisted with database schema design,
SQL implementation, and verification commands.

### Validation

- Database table verification: Passed.
- Synthetic data insertion: Passed.
- Crossing data retrieval: Passed.
- Duplicate crossing prevention: Passed. 