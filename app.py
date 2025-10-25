from flask import Flask, jsonify, request, render_template_string
import mysql.connector
from mysql.connector import Error
import json
import os

app = Flask(__name__)

# Route to serve the home page (landing)
@app.route('/')
def home():
    try:
        with open('index.html', 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return '''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Traffic Management System</title>
        </head>
        <body>
            <h1>Traffic Management System</h1>
            <p>Welcome to the Traffic Management System!</p>
            <a href="/dashboard">Go to Dashboard</a>
        </body>
        </html>
        '''

# Route to serve the dashboard
@app.route('/dashboard')
def dashboard():
    try:
        with open('dashboard.html', 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return '''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Dashboard - Traffic Management System</title>
        </head>
        <body>
            <h1>Dashboard</h1>
            <p>Dashboard is loading...</p>
            <a href="/">Back to Home</a>
        </body>
        </html>
        '''

# Database connection function
def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="2004",
            database="trafficdatabase",
            auth_plugin='mysql_native_password'  # only if MySQL 8+
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

# Helper function to convert rows to dictionaries
def rows_to_dict(cursor, rows):
    columns = [desc[0] for desc in cursor.description]
    return [dict(zip(columns, row)) for row in rows]

# OWNER ROUTES
@app.route('/api/owners', methods=['GET'])
def get_owners():
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM owner")
        rows = cursor.fetchall()
        data = rows_to_dict(cursor, rows)
        
        cursor.close()
        conn.close()
        return jsonify(data)
    except Error as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/owners/<aadhar_no>', methods=['GET'])
def get_owner(aadhar_no):
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM owner WHERE Aadhar_no = %s", (aadhar_no,))
        row = cursor.fetchone()
        
        if row:
            data = rows_to_dict(cursor, [row])[0]
            cursor.close()
            conn.close()
            return jsonify(data)
        else:
            cursor.close()
            conn.close()
            return jsonify({"error": "Owner not found"}), 404
    except Error as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/owners', methods=['POST'])
def create_owner():
    try:
        data = request.get_json()
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO owner (Aadhar_no, Owner_Name, Address, Contact_No, Email)
            VALUES (%s, %s, %s, %s, %s)
        """, (data['aadhar_no'], data['owner_name'], data['address'], 
              data['contact_no'], data['email']))
        
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Owner created successfully"}), 201
    except Error as e:
        # 1062 = ER_DUP_ENTRY (duplicate primary key)
        if getattr(e, 'errno', None) == 1062:
            return jsonify({"error": "Owner with this Aadhar_no already exists"}), 409
        return jsonify({"error": str(e)}), 500

@app.route('/api/owners/<aadhar_no>', methods=['PUT'])
def update_owner(aadhar_no):
    try:
        data = request.get_json()
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE owner SET Owner_Name = %s, Address = %s, Contact_No = %s, Email = %s
            WHERE Aadhar_no = %s
        """, (data['owner_name'], data['address'], data['contact_no'], 
              data['email'], aadhar_no))
        
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Owner updated successfully"})
    except Error as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/owners/<aadhar_no>', methods=['DELETE'])
def delete_owner(aadhar_no):
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("DELETE FROM owner WHERE Aadhar_no = %s", (aadhar_no,))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Owner deleted successfully"})
    except Error as e:
        return jsonify({"error": str(e)}), 500

# VEHICLE ROUTES
@app.route('/api/vehicles', methods=['GET'])
def get_vehicles():
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM vehicle")
        rows = cursor.fetchall()
        data = rows_to_dict(cursor, rows)
        
        cursor.close()
        conn.close()
        return jsonify(data)
    except Error as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/vehicles/<registration_no>', methods=['GET'])
def get_vehicle(registration_no):
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM vehicle WHERE Registration_No = %s", (registration_no,))
        row = cursor.fetchone()
        
        if row:
            data = rows_to_dict(cursor, [row])[0]
            cursor.close()
            conn.close()
            return jsonify(data)
        else:
            cursor.close()
            conn.close()
            return jsonify({"error": "Vehicle not found"}), 404
    except Error as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/vehicles', methods=['POST'])
def create_vehicle():
    try:
        data = request.get_json()
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO vehicle (Registration_No, Vehicle_Type, Aadhar_no)
            VALUES (%s, %s, %s)
        """, (data['registration_no'], data['vehicle_type'], data['aadhar_no']))
        
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Vehicle created successfully"}), 201
    except Error as e:
        if getattr(e, 'errno', None) == 1062:
            return jsonify({"error": "Vehicle with this Registration_No already exists"}), 409
        return jsonify({"error": str(e)}), 500

@app.route('/api/vehicles/<registration_no>', methods=['PUT'])
def update_vehicle(registration_no):
    try:
        data = request.get_json()
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE vehicle SET Vehicle_Type = %s, Aadhar_no = %s
            WHERE Registration_No = %s
        """, (data['vehicle_type'], data['aadhar_no'], registration_no))
        
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Vehicle updated successfully"})
    except Error as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/vehicles/<registration_no>', methods=['DELETE'])
def delete_vehicle(registration_no):
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("DELETE FROM vehicle WHERE Registration_No = %s", (registration_no,))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Vehicle deleted successfully"})
    except Error as e:
        return jsonify({"error": str(e)}), 500

# TRAFFIC SIGNAL ROUTES
@app.route('/api/traffic_signals', methods=['GET'])
def get_traffic_signals():
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM traffic_signal")
        rows = cursor.fetchall()
        data = rows_to_dict(cursor, rows)
        
        cursor.close()
        conn.close()
        return jsonify(data)
    except Error as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/traffic_signals/<signal_id>', methods=['GET'])
def get_traffic_signal(signal_id):
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM traffic_signal WHERE Signal_ID = %s", (signal_id,))
        row = cursor.fetchone()
        
        if row:
            data = rows_to_dict(cursor, [row])[0]
            cursor.close()
            conn.close()
            return jsonify(data)
        else:
            cursor.close()
            conn.close()
            return jsonify({"error": "Traffic signal not found"}), 404
    except Error as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/traffic_signals', methods=['POST'])
def create_traffic_signal():
    try:
        data = request.get_json()
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO traffic_signal (Signal_ID, Location, Status)
            VALUES (%s, %s, %s)
        """, (data['signal_id'], data['location'], data['status']))
        
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Traffic signal created successfully"}), 201
    except Error as e:
        if getattr(e, 'errno', None) == 1062:
            return jsonify({"error": "Traffic signal with this Signal_ID already exists"}), 409
        return jsonify({"error": str(e)}), 500

@app.route('/api/traffic_signals/<signal_id>', methods=['PUT'])
def update_traffic_signal(signal_id):
    try:
        data = request.get_json()
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE traffic_signal SET Location = %s, Status = %s
            WHERE Signal_ID = %s
        """, (data['location'], data['status'], signal_id))
        
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Traffic signal updated successfully"})
    except Error as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/traffic_signals/<signal_id>', methods=['DELETE'])
def delete_traffic_signal(signal_id):
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("DELETE FROM traffic_signal WHERE Signal_ID = %s", (signal_id,))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Traffic signal deleted successfully"})
    except Error as e:
        return jsonify({"error": str(e)}), 500

# VIOLATION ROUTES
@app.route('/api/violations', methods=['GET'])
def get_violations():
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM violation")
        rows = cursor.fetchall()
        data = rows_to_dict(cursor, rows)
        
        cursor.close()
        conn.close()
        return jsonify(data)
    except Error as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/violations/<violation_id>', methods=['GET'])
def get_violation(violation_id):
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM violation WHERE Violation_ID = %s", (violation_id,))
        row = cursor.fetchone()
        
        if row:
            data = rows_to_dict(cursor, [row])[0]
            cursor.close()
            conn.close()
            return jsonify(data)
        else:
            cursor.close()
            conn.close()
            return jsonify({"error": "Violation not found"}), 404
    except Error as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/violations', methods=['POST'])
def create_violation():
    try:
        data = request.get_json()
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO violation (Violation_ID, Status, Fine_Amount, Registration_No, Signal_ID)
            VALUES (%s, %s, %s, %s, %s)
        """, (data['violation_id'], data['status'], data['fine_amount'], 
              data['registration_no'], data['signal_id']))
        
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Violation created successfully"}), 201
    except Error as e:
        if getattr(e, 'errno', None) == 1062:
            return jsonify({"error": "Violation with this Violation_ID already exists"}), 409
        return jsonify({"error": str(e)}), 500

@app.route('/api/violations/<violation_id>', methods=['PUT'])
def update_violation(violation_id):
    try:
        data = request.get_json()
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE violation SET Status = %s, Fine_Amount = %s, Registration_No = %s, Signal_ID = %s
            WHERE Violation_ID = %s
        """, (data['status'], data['fine_amount'], data['registration_no'], 
              data['signal_id'], violation_id))
        
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Violation updated successfully"})
    except Error as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/violations/<violation_id>', methods=['DELETE'])
def delete_violation(violation_id):
    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        cursor.execute("DELETE FROM violation WHERE Violation_ID = %s", (violation_id,))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"message": "Violation deleted successfully"})
    except Error as e:
        return jsonify({"error": str(e)}), 500

# SEARCH ROUTES
@app.route('/api/search', methods=['GET'])
def global_search():
    try:
        query = request.args.get('q', '')
        if not query:
            return jsonify({"error": "Search query is required"}), 400
        
        conn = get_db_connection()
        if not conn:
            return jsonify({"error": "Database connection failed"}), 500
        
        cursor = conn.cursor()
        
        # Check if the query looks like a SQL query
        sql_keywords = ['SELECT', 'INSERT', 'UPDATE', 'DELETE', 'CREATE', 'DROP', 'ALTER', 'SHOW', 'DESCRIBE', 'EXPLAIN']
        is_sql_query = any(keyword in query.upper() for keyword in sql_keywords)
        
        if is_sql_query:
            # Execute raw SQL query
            try:
                cursor.execute(query)
                
                # Handle different types of queries
                if query.upper().strip().startswith('SELECT'):
                    rows = cursor.fetchall()
                    columns = [desc[0] for desc in cursor.description] if cursor.description else []
                    
                    # Return data in tuple format
                    result = {
                        "query_type": "SELECT",
                        "columns": columns,
                        "data": rows,
                        "row_count": len(rows)
                    }
                else:
                    # For non-SELECT queries (INSERT, UPDATE, DELETE)
                    conn.commit()
                    result = {
                        "query_type": "MODIFY",
                        "message": f"Query executed successfully. Rows affected: {cursor.rowcount}",
                        "rows_affected": cursor.rowcount
                    }
                
                cursor.close()
                conn.close()
                return jsonify(result)
                
            except Error as e:
                cursor.close()
                conn.close()
                return jsonify({"error": f"SQL Error: {str(e)}"}), 400
        
        else:
            # Original search functionality for text search
            results = {}
            
            # Search in owners
            cursor.execute("""
                SELECT 'owner' as table_name, Aadhar_no as id, Owner_Name as name, 
                       Address as description FROM owner 
                WHERE Aadhar_no LIKE %s OR Owner_Name LIKE %s OR Address LIKE %s
            """, (f'%{query}%', f'%{query}%', f'%{query}%'))
            results['owners'] = rows_to_dict(cursor, cursor.fetchall())
            
            # Search in vehicles
            cursor.execute("""
                SELECT 'vehicle' as table_name, Registration_No as id, Vehicle_Type as name,
                       CONCAT('Type: ', Vehicle_Type) as description FROM vehicle
                WHERE Registration_No LIKE %s OR Vehicle_Type LIKE %s
            """, (f'%{query}%', f'%{query}%'))
            results['vehicles'] = rows_to_dict(cursor, cursor.fetchall())
            
            # Search in traffic signals
            cursor.execute("""
                SELECT 'traffic_signal' as table_name, Signal_ID as id, Location as name,
                       CONCAT('Location: ', Location, ' - Status: ', Status) as description FROM traffic_signal
                WHERE Signal_ID LIKE %s OR Location LIKE %s OR Status LIKE %s
            """, (f'%{query}%', f'%{query}%', f'%{query}%'))
            results['traffic_signals'] = rows_to_dict(cursor, cursor.fetchall())
            
            # Search in violations
            cursor.execute("""
                SELECT 'violation' as table_name, Violation_ID as id, Status as name,
                       CONCAT('Fine: ₹', Fine_Amount, ' - Vehicle: ', Registration_No) as description FROM violation
                WHERE Violation_ID LIKE %s OR Status LIKE %s OR Registration_No LIKE %s
            """, (f'%{query}%', f'%{query}%', f'%{query}%'))
            results['violations'] = rows_to_dict(cursor, cursor.fetchall())
            
            cursor.close()
            conn.close()
            return jsonify(results)
            
    except Error as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)

