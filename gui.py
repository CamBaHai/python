from PyQt5 import QtWidgets, QtCore, QtGui
import cv2, face_recognition
from face_utils import save_user_image, encode_face_from_image, save_encoding
from db import UserDB

class FaceApp(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.db = UserDB()
        self.setup_ui()
        self.cap = cv2.VideoCapture(0)
        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update_frame)
        self.timer.start(30)

    def setup_ui(self):
        layout = QtWidgets.QHBoxLayout(self)
        ctrl = QtWidgets.QVBoxLayout()

        self.btn_add_cam = QtWidgets.QPushButton("Thêm qua Webcam")
        self.btn_add_cam.clicked.connect(self.add_via_webcam)
        self.btn_add_manual = QtWidgets.QPushButton("Thêm ảnh thủ công")
        self.btn_add_manual.clicked.connect(self.add_manual)
        self.btn_delete = QtWidgets.QPushButton("Xóa người dùng")
        self.btn_delete.clicked.connect(self.delete_user)
        self.list_users = QtWidgets.QListWidget()
        self.load_users()

        ctrl.addWidget(self.btn_add_cam)
        ctrl.addWidget(self.btn_add_manual)
        ctrl.addWidget(self.btn_delete)
        ctrl.addWidget(self.list_users)

        self.lbl_webcam = QtWidgets.QLabel()
        layout.addLayout(ctrl)
        layout.addWidget(self.lbl_webcam)

    def load_users(self):
        self.list_users.clear()
        for u in self.db.list_users():
            self.list_users.addItem(f"{u['id']}: {u['name']}")

    def update_frame(self):
        ret, frame = self.cap.read()
        if ret:
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            h, w, ch = rgb.shape
            qt_img = QtGui.QImage(rgb.data, w, h, ch*w, QtGui.QImage.Format_RGB888)
            self.lbl_webcam.setPixmap(QtGui.QPixmap.fromImage(qt_img))

    def add_via_webcam(self):
        user_id, ok = QtWidgets.QInputDialog.getText(self, 'ID người dùng', 'Nhập ID:')
        if not ok or not user_id: return
        ret, frame = self.cap.read()
        face_locations = face_recognition.face_locations(frame)
        if face_locations:
            top, right, bottom, left = face_locations[0]
            crop = frame[top:bottom, left:right]
            path = save_user_image(user_id, crop)
            enc = encode_face_from_image(path)
            if enc is not None:
                save_encoding(user_id, enc)
                self.db.add_user(user_id, user_id)
                self.load_users()

    def add_manual(self):
        fname, _ = QtWidgets.QFileDialog.getOpenFileName(self, 'Chọn ảnh')
        if fname:
            user_id, ok = QtWidgets.QInputDialog.getText(self, 'ID người dùng', 'Nhập ID:')
            if not ok or not user_id: return
            enc = encode_face_from_image(fname)
            if enc is None:
                QtWidgets.QMessageBox.warning(self, 'Lỗi', 'Không nhận diện được khuôn mặt!')
                return
            save_encoding(user_id, enc)
            self.db.add_user(user_id, user_id)
            self.load_users()

    def delete_user(self):
        item = self.list_users.currentItem()
        if item:
            user_id = item.text().split(':')[0]
            self.db.delete_user(user_id)
            self.load_users()