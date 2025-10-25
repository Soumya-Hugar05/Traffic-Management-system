# Traffic Management System

A comprehensive web-based traffic management system built with Flask (Python) backend and vanilla HTML/CSS/JavaScript frontend. This system provides complete CRUD operations for managing traffic-related data including owners, vehicles, traffic signals, and violations.

## Features

### 🏠 Home Page
- Professional landing page with vehicle logos
- Welcome content and system overview
- Navigation to main dashboard
- Responsive design with modern UI

### 📊 Dashboard
- Real-time statistics overview
- Sidebar navigation for all tables
- Global search functionality across all data
- Professional data tables with action buttons

### 🗃️ Database Management
- **Owner Management**: Complete CRUD operations for vehicle owners
- **Vehicle Management**: Vehicle registration and information tracking
- **Traffic Signal Management**: Monitor and manage traffic signals
- **Violation Management**: Track traffic violations and fines

### 🔍 Advanced Features
- Global search across all tables
- Real-time data updates
- Professional modal forms for data entry
- Responsive design for all screen sizes
- Error handling and validation

## Database Schema

### Owner Table
- `Aadhar_no` (CHAR(12)) - Primary Key
- `Owner_Name` (VARCHAR(50))
- `Address` (VARCHAR(100))
- `Contact_No` (VARCHAR(15))
- `Email` (VARCHAR(50))

### Vehicle Table
- `Registration_No` (VARCHAR(15)) - Primary Key
- `Vehicle_Type` (VARCHAR(30))
- `Aadhar_no` (CHAR(12)) - Foreign Key

### Traffic_Signal Table
- `Signal_ID` (VARCHAR(10)) - Primary Key
- `Location` (VARCHAR(100))
- `Status` (VARCHAR(15))

### Violation Table
- `Violation_ID` (VARCHAR(10)) - Primary Key
- `Status` (VARCHAR(15))
- `Fine_Amount` (DECIMAL(10,2))
- `Registration_No` (VARCHAR(15)) - Foreign Key
- `Signal_ID` (VARCHAR(10)) - Foreign Key

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- MySQL Server
- Web browser

### Step 1: Database Setup
1. Create a MySQL database named `trafficdatabase`
2. Create the tables using the following SQL commands:

```sql
-- Create Owner table
CREATE TABLE owner (
    Aadhar_no CHAR(12) PRIMARY KEY,
    Owner_Name VARCHAR(50) NOT NULL,
    Address VARCHAR(100) NOT NULL,
    Contact_No VARCHAR(15) NOT NULL,
    Email VARCHAR(50) NOT NULL
);

-- Create Vehicle table
CREATE TABLE vehicle (
    Registration_No VARCHAR(15) PRIMARY KEY,
    Vehicle_Type VARCHAR(30) NOT NULL,
    Aadhar_no CHAR(12) NOT NULL,
    FOREIGN KEY (Aadhar_no) REFERENCES owner(Aadhar_no)
);

-- Create Traffic_Signal table
CREATE TABLE traffic_signal (
    Signal_ID VARCHAR(10) PRIMARY KEY,
    Location VARCHAR(100) NOT NULL,
    Status VARCHAR(15) NOT NULL
);

-- Create Violation table
CREATE TABLE violation (
    Violation_ID VARCHAR(10) PRIMARY KEY,
    Status VARCHAR(15) NOT NULL,
    Fine_Amount DECIMAL(10,2) NOT NULL,
    Registration_No VARCHAR(15) NOT NULL,
    Signal_ID VARCHAR(10) NOT NULL,
    FOREIGN KEY (Registration_No) REFERENCES vehicle(Registration_No),
    FOREIGN KEY (Signal_ID) REFERENCES traffic_signal(Signal_ID)
);
```

### Step 2: Python Environment Setup
1. Install required packages:
```bash
pip install -r requirements.txt
```

### Step 3: Configuration
1. Update database credentials in `app.py` if needed:
```python
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="2004",  # Update with your MySQL password
        database="trafficdatabase",
        auth_plugin='mysql_native_password'
    )
```

### Step 4: Run the Application
1. Start the Flask server:
```bash
python app.py
```

2. Open your web browser and navigate to:
   - Home page: `http://localhost:5000` (or open `index.html` directly)
   - Dashboard: `http://localhost:5000` (or open `dashboard.html` directly)

## API Endpoints

### Owner Endpoints
- `GET /api/owners` - Get all owners
- `GET /api/owners/<aadhar_no>` - Get specific owner
- `POST /api/owners` - Create new owner
- `PUT /api/owners/<aadhar_no>` - Update owner
- `DELETE /api/owners/<aadhar_no>` - Delete owner

### Vehicle Endpoints
- `GET /api/vehicles` - Get all vehicles
- `GET /api/vehicles/<registration_no>` - Get specific vehicle
- `POST /api/vehicles` - Create new vehicle
- `PUT /api/vehicles/<registration_no>` - Update vehicle
- `DELETE /api/vehicles/<registration_no>` - Delete vehicle

### Traffic Signal Endpoints
- `GET /api/traffic_signals` - Get all traffic signals
- `GET /api/traffic_signals/<signal_id>` - Get specific signal
- `POST /api/traffic_signals` - Create new signal
- `PUT /api/traffic_signals/<signal_id>` - Update signal
- `DELETE /api/traffic_signals/<signal_id>` - Delete signal

### Violation Endpoints
- `GET /api/violations` - Get all violations
- `GET /api/violations/<violation_id>` - Get specific violation
- `POST /api/violations` - Create new violation
- `PUT /api/violations/<violation_id>` - Update violation
- `DELETE /api/violations/<violation_id>` - Delete violation

### Search Endpoint
- `GET /api/search?q=<query>` - Global search across all tables

## Usage

### Adding Data
1. Navigate to the desired table using the sidebar
2. Click the "Add" button
3. Fill in the required information
4. Click "Save" to store the data

### Editing Data
1. Click the edit button (pencil icon) next to any record
2. Modify the information in the form
3. Click "Save" to update the record

### Searching Data
1. Use the global search bar at the top of the dashboard
2. Enter any search term to find matching records across all tables
3. Results will be displayed in a modal with categorized results

### Viewing Statistics
1. The dashboard shows real-time statistics for all tables
2. Numbers update automatically when data is added or removed

## File Structure
```
dbmsMP/
├── app.py                 # Flask backend server
├── index.html            # Home page
├── dashboard.html       # Main dashboard
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Technologies Used
- **Backend**: Flask (Python)
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Styling**: Custom CSS with Font Awesome icons
- **API**: RESTful API design

## Browser Compatibility
- Chrome (recommended)
- Firefox
- Safari
- Edge

## Troubleshooting

### Common Issues
1. **Database Connection Error**: Ensure MySQL is running and credentials are correct
2. **CORS Issues**: The Flask-CORS package is included to handle cross-origin requests
3. **Port Already in Use**: Change the port in `app.py` if 5000 is occupied

### Support
For issues or questions, please check:
1. Database connection and credentials
2. Python package installations
3. Browser console for JavaScript errors
4. Flask server logs for backend errors

## License
This project is created for educational purposes. Feel free to modify and use as needed.

