# Dynamic Device Status Dashboard

Flask + PostgreSQL + JavaScript project for monitoring device online/offline status.

## Setup
1. Create DB
   psql -U postgres -d devicemon -f database/schema.sql
   psql -U postgres -d devicemon -f database/seed.sql
2. Install
   pip install -r requirements.txt
3. Run
   python app.py
   visit http://localhost:5000
4. Optional simulator.py to insert random readings