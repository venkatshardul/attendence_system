import dlib
import numpy as np
from sklearn.svm import SVC
import streamlit as st
from src.database.db import get_all_students
import face_recognition_models

@st.cache_resource
def load_dlib_models():
    detector=dlib.get_frontal_face_detector()

    sp=dlib.shape_predictor(
        face_recognition_models.pose_predictor_model_location()
    )

    facerec=dlib.face_recognition_model_v1(
        face_recognition_models.face_recognition_model_location()
    )

    return detector,sp,facerec

def get_face_embedding(image_np):
    detector, sp, facerec = load_dlib_models()

    st.write("Image Shape:", image_np.shape)
    st.write("Image Type:", image_np.dtype)

    faces = detector(image_np, 1)

    st.write("Faces Detected:", len(faces))

    encodings = []

    for face in faces:
        shape = sp(image_np, face)

        face_descriptor = facerec.compute_face_descriptor(
            image_np,
            shape,
            1
        )

        encodings.append(np.array(face_descriptor))

    return encodings
@st.cache_resource
def get_trained_model():
    X=[]#embeddings
    Y=[]#ids

    student_db= get_all_students()#getting all the student fro the db

    if not student_db:
        return None
    
    for student in student_db:
        embedding = student.get('face_embedding') #the data store the face_embeddings in face_wmbeddings the get
        if embedding:
            X.append(np.array(embedding))      #storeing that in x 
            Y.append(student.get('student_id'))

    if len(X)==0:
        return 0
    
    clf = SVC(kernel="linear", class_weight="balanced")  #classfiet the predict 

    try:
        clf.fit(X,Y)
    except ValueError:
        pass
    return {'clf':clf,"X":X,"Y":Y}

def train_classifier():
    st.cache_resource.clear()
    model_data=get_trained_model()
    return bool(model_data)

def predict_attendence(class_image_np):
    encodings=get_face_embedding(class_image_np)#GET ALL THE FACE EMBED POSSOBLE FORM THE IMAGE

    detected_student={}

    model_data=get_trained_model()

    if not model_data:
        return detected_student,[],len(encodings)

    clf=model_data['clf'] 
    X=model_data['X']
    Y=model_data['Y']

    all_students = sorted(list(set(Y)))


    for encoding in encodings:
        if (len(all_students)>=2):
            predicted_id=int(clf.predict([encoding])[0])

        else:
            predicted_id=int(all_students[0])

        student_embedding = X[Y.index(predicted_id)]

        best_match_score=np.linalg.norm(student_embedding-encoding)

        resemblance_threshold=0.6

        if best_match_score<=resemblance_threshold:
            detected_student[predicted_id]=True

    return detected_student,all_students ,len(encodings)
