# I See You

I SEE YOU is a full-stack streaming engagement analytics platform built with FastAPI, PostgreSQL and React. The system tracks user session data and provides actionable insights into engagement, retention and behavioral trends through a REST API and interactive dashboard.

---

## Overview

This project simulates the analytics infrastructure of a modern streaming platform. It processes session-level data stored in PostgreSQL, exposes analytical metrics through FastAPI endpoints and visualizes them using a React dashboard.

This project demonstrates:

- Backend API development with FastAPI  
- Analytical SQL and KPI computation  
- Full-stack integration  
- Data visualization  


---

## Core Metrics

- Daily Active Users (DAU)
- Weekly Active Users (WAU)
- Monthly Active Users (MAU)
- Stickiness Ratio (DAU / MAU)
- Device Distribution
- 7-Day Retention Rate
- Average Session Duration
- Power Users (Top 50 users by activity)

---

## Architecture

<pre>
React (Vite Frontend)
        ↓
FastAPI Backend
        ↓
PostgreSQL Database
</pre>

The frontend consumes REST endpoints exposed by the backend.  
The backend executes analytical SQL queries against PostgreSQL.

---

## Tech Stack

### Backend
- FastAPI
- SQLAlchemy
- Uvicorn
- PostgreSQL

### Frontend
- React
- Vite
- Axios
- Recharts

---

## Project Structure

<pre>
streamsight-analytics/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── routes/
│   │   └── metrics.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
└── README.md
</pre>

---

## Backend Setup

### 1. Navigate to backend directory

<pre>
cd backend
</pre>

### 2. Install dependencies

<pre>
pip install -r requirements.txt
</pre>

### 3. Start the server

<pre>
uvicorn backend.main:app --reload
</pre>

Backend runs at:

<pre>
http://127.0.0.1:8000
</pre>

Interactive API documentation (Swagger UI):

<pre>
http://127.0.0.1:8000/docs
</pre>

---

## Frontend Setup

### 1. Navigate to frontend directory

<pre>
cd frontend
</pre>

### 2. Install dependencies

<pre>
npm install
</pre>

### 3. Start development server

<pre>
npm run dev
</pre>

Frontend runs at:

<pre>
http://localhost:5173
</pre>

---

## Example API Responses

### GET /metrics/dau

<pre>
{
  "2026-02-01": 124,
  "2026-02-02": 138,
  "2026-02-03": 121
}
</pre>

### GET /metrics/stickiness

<pre>
{
  "dau": 446,
  "mau": 9938,
  "stickiness_ratio":0.0449
}
</pre>

### GET /metrics/device-distribution

<pre>
{
  "mobile": 10035,
  "web": 9965,
  "tablet": 9917
}
</pre>

---

## Key Analytical Concepts Implemented

- Aggregation queries using GROUP BY  
- Time-based filtering using SQL intervals  
- Retention analysis using Common Table Expressions (CTEs)  
- Distinct user counting strategies  
- KPI computation (DAU, WAU, MAU, Stickiness)  
- Behavioral segmentation (Power Users)  
- Session duration calculation using timestamp differences  

---

## Engineering Highlights

- Stickiness calculation based on latest dataset date  
- Safe division using NULLIF to prevent runtime errors  
- Modular backend routing with FastAPI  
- Clean separation between backend and frontend  
- Responsive data visualizations using Recharts  

---

## Future Improvements

- Authentication and role-based access control  
- Docker containerization  
- Cloud deployment (Render, Railway, AWS)  
- Real-time analytics using WebSockets  
- Advanced metrics such as churn rate and lifetime value (LTV)  


---

## License

This project is built for educational and portfolio purposes.
