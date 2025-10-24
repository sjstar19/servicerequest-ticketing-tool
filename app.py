# app.py - main application entry for ticketing (SQL Server via pyodbc)
import os
from flask import Flask
from config import Config
from flask_mail import Mail
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base
import auth

app = Flask(__name__)
app.config.from_object(Config)

# Mail (optional)
try:
    mail = Mail(app)
except Exception:
    mail = None

# Database engine using SQL Server via pyodbc
engine = create_engine(app.config["SQLALCHEMY_DATABASE_URI"], echo=False, future=True)
# create tables if they don't exist (requires appropriate permissions)
Base.metadata.create_all(engine)

DBSession = sessionmaker(bind=engine, expire_on_commit=False)

# initialize login manager after DBSession created
auth.init_app(app, DBSession)

# Register routes (blueprint)
from routes import bp as main_bp
app.register_blueprint(main_bp)

# expose objects for import in other modules
app.engine = engine
app.DBSession = DBSession
app.mail = mail

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
