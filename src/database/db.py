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


def get_all_students():
    response=supabase.table('student').select('*').execute()
    return response.data

def create_student(new_name, face_embedding=None, voice_embedding=None):
    try:
        data = {
            "name": new_name,
            "face_embedding": face_embedding,
            "voice_embedding": voice_embedding
        }

        response = supabase.table("student").insert(data).execute()
        return response.data

    except Exception as e:
        print("ERROR:", e)
        raise


def create_subject(subject_code,name,section,teacher_id):
    data={"subject_code":subject_code,"name":name,"Section":section,"teacher_id":teacher_id}
    response=supabase.table("subject").insert(data).execute()
    return  response.data


def get_teacher_subject(teacher_id):
    response=supabase.table("subject").select("*,subject_students(count),attendance_logs(timestamp)").eq("teacher_id",teacher_id).execute()
    subjects=response.data

    for sub in subjects:
        sub['total_students']=sub.get('subject_student',[{0}])[0].get('count',0)if sub.get('subject_students')else 0
        attendence=sub.get('attendance_logs',[])
        unique_sessions=len(set(log['timestamp'] for log in attendence))
        sub['total_classes']= unique_sessions

        sub.pop('subject_student',None)
        sub.pop('attendance_logs',None)

    return subjects



