# Gene-Expression-App

Gene Expression Analysis Dashboard
Overview
This project is a full-stack web application for analyzing and visualizing gene expression data. It allows users to load biological datasets, filter gene expression levels, and view interactive charts to better understand patterns across conditions.
The goal of this project is to demonstrate software engineering skills applied to a real-world bioinformatics problem, including backend API development, database design, and frontend data visualization.
Features
Load sample gene expression dataset
Store and manage data using a relational database (SQLite)
Filter genes by expression level
Compute summary statistics (average expression)
Visualize gene expression using interactive bar charts
Tech Stack
Frontend: React, Chart.js
Backend: Python (Flask)
Database: SQLite
Tools: Git, REST APIs
Project Structure
portfolio-tracker/
  backend/
    app.py
    models.py
    routes.py
    sample_data.json
  frontend/
    src/
      App.js
Getting Started
1. Clone the Repository
git clone https://github.com/your-username/gene-expression-dashboard.git
cd gene-expression-dashboard
2. Setup Backend
cd backend
python3 -m venv venv
source venv/bin/activate
pip install flask flask-cors
python app.py
Backend runs on: http://127.0.0.1:5000
3. Setup Frontend
cd frontend
npm install
npm install chart.js react-chartjs-2
npm start
Frontend runs on: http://localhost:3000
API Endpoints
POST /load-data → Load sample dataset
GET /genes → Retrieve all genes
GET /genes/filter?min_expression=VALUE → Filter genes
GET /summary → Get average expression
Future Improvements
Upload custom CSV datasets
Add line charts and condition comparisons
Deploy application to cloud platform
Add authentication and user sessions