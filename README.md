# Telangana Birth & Death Analytics Dashboard

A full-stack interactive dashboard for visualizing Telangana district-wise birth and death statistics. The application provides district-level analysis with interactive maps, charts, gender distribution, and detailed views for Gram Panchayats, Municipalities, and Municipal Corporations.

---

## Project Overview

The Telangana Birth & Death Analytics Dashboard is designed to transform raw demographic data into meaningful visual insights.

Users can explore:

- District-wise birth and death statistics
- Male, female, and other gender analysis
- Interactive Telangana district map
- Gram Panchayat-level details
- Municipality-level details
- Municipal Corporation-level details
- Search-based data exploration
- Data visualization through charts and tables

---

# Features

## Dashboard

- Total districts overview
- Total births and deaths
- Interactive Telangana map
- District selection
- District-wise birth and death comparison
- Data tables and visual analytics


## Birth Statistics

- Birth count analysis
- District comparison
- Gender distribution
- Visual charts for better understanding


## Death Statistics

- Death count analysis
- District-wise comparison
- Gender-based analysis
- Interactive visual representation


## District Analysis

- Detailed district information
- Birth and death summary
- Local administration statistics


## Gram Panchayat Module

- District-based Gram Panchayat filtering
- Search Gram Panchayat names
- Total births and deaths
- Male, female, and other birth analysis
- Top 10 Gram Panchayat comparison chart
- Gender distribution visualization
- Detailed data table


## Municipality Module

- District-based municipality filtering
- Search municipalities
- Birth and death statistics
- Gender analysis
- Charts and tables


## Municipal Corporation Module

- Corporation-level demographic analysis
- Birth and death statistics
- Gender distribution
- Data visualization

---

# Technology Stack

## Frontend

- React.js
- Vite
- JavaScript
- Bootstrap
- React Router
- Axios
- Recharts
- Chart.js
- React Leaflet


## Backend

- Python
- Django
- Django REST Framework


## Database

- SQLite


## Mapping

- Leaflet
- Telangana District GeoJSON Maps


---

# Project Structure

```
BirthDeathDashboard/

│
├── backend/
│   ├── manage.py
│   ├── records/
│   ├── db.sqlite3
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── layouts/
│   │   ├── services/
│   │   └── styles/
│   │
│   ├── package.json
│   └── vite.config.js
│
├── Maps/
│   └── Telangana GeoJSON files
│
└── README.md

```

---

# Installation Guide

## Clone Repository

```bash
git clone https://github.com/Sanjana210806/BirthDeathDashboard.git
```

Navigate into project:

```bash
cd BirthDeathDashboard
```

---

# Backend Setup (Django)

Go to backend folder:

```bash
cd backend
```

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run migrations:

```bash
python manage.py migrate
```

Start Django server:

```bash
python manage.py runserver
```

Backend runs at:

```
http://127.0.0.1:8000/
```

---

# Frontend Setup (React)

Open another terminal.

Go to frontend:

```bash
cd frontend
```

Install packages:

```bash
npm install
```

Start React application:

```bash
npm run dev
```

Frontend runs at:

```
http://localhost:5173/
```

---

# API Endpoints

## Dashboard Summary

```
GET /api/dashboard/
```

## District Details

```
GET /api/district/<district_name>/
```

## District Table

```
GET /api/districts/
```

## Gram Panchayat Data

```
GET /api/gram-panchayats/<district_name>/
```

## Municipality Data

```
GET /api/municipalities/<district_name>/
```

## Corporation Data

```
GET /api/corporations/<district_name>/
```

---

# Data Visualization

The dashboard uses:

- Bar Charts
- Doughnut Charts
- Gender Distribution Charts
- Birth vs Death Comparison Charts
- Interactive Maps
- Data Tables


---

# Future Improvements

- User authentication
- Cloud database deployment
- Real-time data updates
- Advanced filtering options
- Deployment on cloud platforms
- Automated report generation


---

# Author

**Sanjana Sree Kanchi**

Data Science & Artificial Intelligence

---

# License

This project is developed for educational and analytical purposes.
