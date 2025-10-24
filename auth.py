# auth.py
from flask_login import LoginManager, UserMixin
from models import User
from utils import verify_password, hash_password

login_manager = LoginManager()
_db_session_factory = None  # set by init_app


class UserObj(UserMixin):
    def __init__(self, user):
        # flask-login uses .id attribute; set to the primary key
        self.id = user.UserId
        self.user = user

    @property
    def email(self):
        return self.user.Email


@login_manager.user_loader
def _load_user(user_id):
    """Flask-Login user_loader wrapper that uses the DBSession factory set by init_app."""
    global _db_session_factory
    if not _db_session_factory:
        return None
    session = _db_session_factory()
    try:
        u = session.query(User).filter(User.UserId == int(user_id)).first()
        if u:
            return UserObj(u)
        return None
    finally:
        session.close()


def init_app(app, db_session_factory):
    """
    Initialize auth with the Flask app and a SQLAlchemy sessionmaker factory.

    Call this from app.py after creating DBSession (a sessionmaker).
    """
    global _db_session_factory
    _db_session_factory = db_session_factory
    login_manager.init_app(app)
    try:
        login_manager.login_view = "main.login"
    except Exception:
        pass


def authenticate(session, email, password):
    """
    Authenticate using a SQLAlchemy session instance.
    Returns a UserObj on success, or None on failure.
    """
    user = session.query(User).filter(User.Email == email).first()
    if not user:
        return None
    if verify_password(password, user.PasswordHash):
        return UserObj(user)
    return None


def create_user(session, full_name, employee_id, email, password, role_id=1):
    """
    Create a new user. Expects a SQLAlchemy session instance.
    Returns the created User model instance.
    """
    pw_hash = hash_password(password)
    user = User(FullName=full_name, EmployeeId=employee_id, Email=email, PasswordHash=pw_hash)
    session.add(user)
    session.commit()
    # try to assign role if UserRoles exists
    try:
        session.execute(
            "INSERT INTO UserRoles (UserId, RoleId) VALUES (:uid,:rid)",
            {"uid": user.UserId, "rid": role_id},
        )
        session.commit()
    except Exception:
        session.rollback()
    return user
