import json
import os
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# --- CONFIGURATION ---
MONGO_URI = os.getenv("MONGO_URI")

# Connect to MongoDB (we handle connection errors gracefully inside routes)
try:
    client = MongoClient(MONGO_URI)
    db = client['flask_assignment_db'] 
    collection = db['users']           
except Exception as e:
    print(f"Warning: Could not connect to MongoDB immediately: {e}")

# --- PART 1: API Route ---
@app.route('/api', methods=['GET'])
def get_json_data():
    try:
        with open('data.json', 'r') as file:
            data = json.load(file)
        return jsonify(data)
    except FileNotFoundError:
        return jsonify({"error": "Data file not found"}), 404

# --- PART 2: Frontend Form ---
@app.route('/', methods=['GET'])
def index():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit_data():
    try:
        username = request.form.get('username')
        email = request.form.get('email')

        # Insert into MongoDB
        collection.insert_one({"username": username, "email": email})

        return redirect(url_for('success'))

    except PyMongoError as e:
        return render_template('form.html', error=f"Database Error: {str(e)}")
    except Exception as e:
        return render_template('form.html', error=f"Error: {str(e)}")

@app.route('/success')
def success():
    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)