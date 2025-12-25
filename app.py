from flask import Flask,request,render_template
from dotenv import load_dotenv
import os

load_dotenv()   

MONGO_URI = os.getenv('MONGO_URI')

from pymongo.mongo_client import MongoClient

client = MongoClient(MONGO_URI)
db=client.test
collection=db['flaskpractice']

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    form_data= request.form.to_dict()
    try:
        collection.insert_one(form_data)
        return "Data submitted successfully!"
    except PyMongoError as e:
        return render_template("Index.html", error =str(e) , Message="An error occurred while submitting the data.")

if __name__ == '__main__':
    app.run(debug=True)