from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

uri = "mongodb+srv://bunty:1234@cluster0.a2vopiy.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = MongoClient(uri, server_api=ServerApi('1'))
try:
    client.admin.command('ping')
    print(" Successfully connected to MongoDB Atlas!")
except Exception as e:
    print(" MongoDB connection error:", e)

db = client["userDB"]
collection = db["users"]

@app.route('/')
def index():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    age = request.form['age']

    # Insert into MongoDB
    collection.insert_one({'name': name, 'email': email, 'age': age})

    # Redirect to success page
    return redirect(url_for('success'))

@app.route('/success')
def success():
    return render_template('success.html', message="Form submitted successfully!")

if __name__ == '__main__':
    app.run(debug=True)
