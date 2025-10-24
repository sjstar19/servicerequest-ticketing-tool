# auth.py
from flask_login import LoginManager, UserMixin, login_user, logout_user, current_user
from models import User
from utils import verify_password, hash_password
from sqlalchemy.orm import Session

login_manager = LoginManager()

class UserObj(UserMixin):
    def __init__(self, user):
        self.id = user.UserId
        self.user = user

@login_manager.user_loader
def load_user(user_id):
    # user loader expects int id
    from app import DBSession
    session = DBSession()
    u = session.query(User).filter(User.UserId == int(user_id)).first()
    session.close()
    if u:
        return UserObj(u)
    return None

def authenticate(session, email, password):
    user = session.query(User).filter(User.Email == email).first()
    if not user:
        return None
    if verify_password(password, user.PasswordHash):
        return UserObj(user)
    return None

def create_user(session, full_name, employee_id, email, password, role_id=1):
    pw_hash = hash_password(password)
    user = User(FullName=full_name, EmployeeId=employee_id, Email=email, PasswordHash=pw_hash)
    session.add(user)
    session.commit()
    # assign role
    session.execute("INSERT INTO UserRoles (UserId, RoleId) VALUES (:uid,:rid)", {'uid': user.UserId, 'rid': role_id})
    session.commit()
    return user
