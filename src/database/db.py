from src.database.config import supabase
import bcrypt


def hash_pass(password):
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


def check_pass(password, hashed_password):
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )


# ✅ ADD THIS FUNCTION
def check_teacher_exists(username):
    response = (
        supabase.table("teacher")
        .select("username")
        .eq("username", username)
        .execute()
    )
    return len(response.data) > 0


# ✅ ADD THIS FUNCTION
def create_teacher(username, password, name):
    data = {
        "username": username,
        "password": hash_pass(password),
        "name": name
    }

    response = (
        supabase.table("teacher")
        .insert(data)
        .execute()
    )

    return response.data


def teacher_login(username, password):
    response = (
        supabase.table("teacher")
        .select("*")
        .eq("username", username)
        .execute()
    )

    if response.data:
        teacher = response.data[0]

        if check_pass(password, teacher["password"]):
            return teacher

    return None