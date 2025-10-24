# config.py

class Config:
    # ====== APP CORE ======
    SECRET_KEY = '40f49a8211553b78a2fa46ded697f12fcf264449e8834edce17d80760e1685e1'

    # ====== DATABASE (SQL Server via pyodbc) ======
    SQLALCHEMY_DATABASE_URI = (
        "mssql+pyodbc://sa:Siddharth@123@localhost:1433/TicketingDB"
        "?driver=ODBC+Driver+18+for+SQL+Server"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # ====== GMAIL SMTP SETTINGS ======
    MAIL_SERVER = 'smtp.gmail.com'
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USE_SSL = False
    MAIL_USERNAME = 'techniciamarketing@gmail.com'
    MAIL_PASSWORD = 'your_app_password'  # Use a Gmail App Password (not your normal Gmail password)
    MAIL_DEFAULT_SENDER = 'techniciamarketing@gmail.com'
