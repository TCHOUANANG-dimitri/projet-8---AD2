# Cameroon Agricultural Commerce Analysis Project

## Overview

This project is an advanced data analysis and visualization platform designed to explore and analyze Cameroon's international agricultural trade patterns. Built for the ENSPD Douala (AD2 Project 8), it provides comprehensive statistical analysis, forecasting, and clustering capabilities for agricultural commodities including cacao, coffee, cotton, and bananas.

## Project Objectives

- Analyze historical trade data (exports and imports) for key agricultural products
- Identify trends and patterns in Cameroon's agricultural commerce
- Perform statistical modeling and time-series forecasting using ARIMA
- Cluster and segment trade data using machine learning algorithms
- Generate insights through dimensionality reduction techniques (PCA, LDA)
- Provide a user-friendly web interface for data exploration and analysis

## Technical Stack

### Backend
- **Framework**: FastAPI (Python)
- **Server**: Uvicorn
- **Database**: SQLite (for user management)
- **Data Processing**: 
  - Pandas, NumPy
  - Scikit-learn (ML algorithms)
  - Statsmodels (Time-series analysis)
  - SciPy (Statistical computations)

### Frontend
- HTML5, CSS3, JavaScript
- Chart.js for data visualization
- Responsive dashboard interface

### Data Sources
- FAOSTAT agricultural trade data
- CSV datasets containing export/import statistics and quantities

## Project Structure

```
.
├── app/                          # Main application directory
│   ├── main.py                   # FastAPI backend server
│   └── static/                   # Frontend assets
│       ├── index.html            # Dashboard interface
│       ├── app.js                # Client-side logic
│       └── style.css             # Styling
├── Code/
│   └── Code_complet_projet_8.ipynb  # Jupyter notebook with analysis
├── Datasets/                     # Data directory
│   ├── FAOSTAT_data_fr_5-2-2026.csv
│   ├── cmo_processed.csv
│   └── [other CSV datasets]
├── requirements.txt              # Python dependencies
├── read_nb.py                    # Utility for reading notebook cells
└── start.bat                     # Application startup script

```

## Key Features

### User Management
- Three user roles: Admin, Analyst, Invite
- Authentication and session management
- User account creation and role-based access control

### Data Analysis Capabilities
- Product grouping and normalization
- Commodity classification into 4 families: Cacao, Coffee, Cotton, Bananas
- Normalization and standardization of trade metrics
- Missing data handling and preprocessing

### Statistical Methods
- **Principal Component Analysis (PCA)**: Dimensionality reduction
- **Linear Discriminant Analysis (LDA)**: Feature extraction
- **K-Means Clustering**: Pattern discovery
- **Linear Regression**: Trend analysis
- **ARIMA Modeling**: Time-series forecasting
- **Augmented Dickey-Fuller Test**: Stationarity testing
- **Silhouette Score**: Cluster evaluation

### Data Visualization
- Interactive charts and graphs
- Real-time data filtering and exploration
- Dashboard-based reporting

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup Instructions

1. Clone or download the project directory

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Navigate to the project directory:
   ```bash
   cd path/to/Projet\ AD2
   ```

4. Run the application using the startup script:
   ```bash
   start.bat
   ```

   Or manually start the FastAPI server:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

5. Access the web interface:
   Open your browser and navigate to `http://localhost:8000`

## Default Credentials

The system initializes with three default user accounts:

| Username | Password      | Role     |
|----------|---------------|----------|
| admin    | admin123      | Admin    |
| analyste | analyste123   | Analyst  |
| invite   | invite        | Guest    |

## Dependencies

Key Python packages (see requirements.txt):
- fastapi (>= 0.110.0)
- uvicorn (>= 0.29.0)
- pandas (>= 2.0.0)
- numpy (>= 1.26.0)
- scikit-learn (>= 1.4.0)
- statsmodels (>= 0.14.0)
- scipy (>= 1.12.0)
- openpyxl (>= 3.1.0)
- python-multipart (>= 0.0.9)

## Usage

### Accessing the Dashboard
1. Login with your credentials (admin/analyst/guest)
2. Navigate through the dashboard to view analysis results
3. Filter data by product, year, or trade type
4. Export reports and visualizations

### Data Analysis Workflow
1. Load datasets from the Datasets folder
2. Normalize and preprocess commodity data
3. Apply statistical analysis techniques
4. Generate visualizations and reports
5. Export results or forecasts

### Jupyter Notebook
The complete analysis code and methodology is documented in:
`Code/Code_complet_projet_8.ipynb`

Run it with:
```bash
jupyter notebook Code/Code_complet_projet_8.ipynb
```

## API Endpoints

The FastAPI backend provides RESTful endpoints for:
- User authentication and management
- Data retrieval and filtering
- Statistical analysis computation
- Clustering and prediction
- Report generation and export

Authentication is required with Bearer tokens in the Authorization header.

## Data Preprocessing

The application automatically:
- Normalizes product names across different naming conventions
- Handles French and English column names
- Groups product variants into commodity families
- Standardizes units and values
- Cleans and validates trade data

## Project Contributors

Developed as part of the Advanced Data Analysis program at ENSPD Douala (Project 8).

## Notes

- Database (SQLite) is automatically initialized on first run
- All sessions are in-memory and reset on application restart
- Character encoding is handled for French accents and special characters
- Warnings are suppressed to keep console output clean

## Support

For issues, questions, or contributions, refer to the project documentation or contact the development team.

---

Last Updated: May 2026
Project Version: 1.0.0
