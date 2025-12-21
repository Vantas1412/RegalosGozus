import flask 
from flask import Flask, jsonify, request
app = Flask(__name__)
@app.route('/')
def home():
    return "Welcome to the Home Page!"