from flask import Flask
from controllers import *

def create_db(app:Flask):
    with app.app_context():
        # db.drop_all()
        db.create_all()