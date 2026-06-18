import os, cv2, numpy as np, face_recognition
from config import images_dir, encodings_dir

def ensure_dirs():
    os.makedirs(images_dir, exist_ok=True)
    os.makedirs(encodings_dir, exist_ok=True)

def save_user_image(user_id, image: np.ndarray):
    ensure_dirs()
    timestamp = int(cv2.getTickCount() / cv2.getTickFrequency())
    filename = f"user_{user_id}_{timestamp}.jpg"
    path = os.path.join(images_dir, filename)
    cv2.imwrite(path, image)
    return path

def encode_face_from_image(image_path):
    img = face_recognition.load_image_file(image_path)
    encs = face_recognition.face_encodings(img)
    return encs[0] if encs else None

def save_encoding(user_id, encoding: np.ndarray):
    ensure_dirs()
    path = os.path.join(encodings_dir, f"{user_id}.npy")
    np.save(path, encoding)
    return path