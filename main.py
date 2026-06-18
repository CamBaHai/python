from PyQt5 import QtWidgets
from gui import FaceApp
import sys

def main():
    app = QtWidgets.QApplication(sys.argv)
    win = FaceApp()
    win.setWindowTitle('Ứng dụng nhận diện khuôn mặt')
    win.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()