from app.user.model import create_user, get_all_users

def add_user(name: str, family: str, birth_date: str):
    for user in get_all_users():
        if user["name"] == name and user["family"] == family:
            return False, "User already exists"
    
    create_user(name, family, birth_date)
    return True, None

def list_users():
    return get_all_users()
