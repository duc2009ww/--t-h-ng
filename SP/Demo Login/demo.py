from PyQt6.QtWidgets import QMainWindow, QApplication, QWidget, QListWidgetItem, QVBoxLayout, QLabel, QDialog, \
                            QLineEdit, QDialogButtonBox, QFormLayout, QMessageBox
from PyQt6.QtGui import QPixmap
import sys
from PyQt6 import uic
import json
 
def load_data():
    with open(r"D:\Đặt hàng\Demo Login\acc.json", "r") as file:
        return json.load(file)
 
 
class login(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(r"D:\Đặt hàng\SP\app\ui\login.ui", self)
        self.btnLogin.clicked.connect(self.check)
        self.btn_register.clicked.connect(self.change_to_register)
 
    def check(self):
        username = self.txtEmail.text()
        password = self.txtPassword.text()
 
        if not username:
            QMessageBox.information(self, "!!!", "Không được để trống username")
        elif not password:
            QMessageBox.information(self, "!!!", "Không được để trống mật khẩu")
        else:
            data = load_data()
            for user in data:
                if user["acc"] == username and user["passw"] == password:
                    r_main.show()
                    self.close()
                    return
            else:
                QMessageBox.information(self, "!!!", "Bạn đã nhập sai tài khoản hoặc mật khẩu hay tài khoảng không tồn tại")
 
    def change_to_register(self):
        r_register.show()
        self.close()
 
class Register(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(r"D:\Đặt hàng\SP\app\ui\Signup.ui", self)
        self.btnRegister.clicked.connect(self.create_user)
        self.btn_Login.clicked.connect(self.change_to_login)
 
    def create_user(self):
        account = self.txtEmail.text()
        username = self.txtUsername.text()
        password = self.txtPassword.text()
        data = load_data()
        data.append({
            "acc": account,
            "passw": password
        })
 
        if not account:
            QMessageBox.information(self, "!!!", "Không được để trống tài khoản")
        elif not username:
            QMessageBox.information(self, "!!!", "Không được để trống username")
        elif not password:
            QMessageBox.information(self, "!!!", "Không được để trống mật khẩu")
        else:
            with open(r"D:\Đặt hàng\Demo Login\acc.json", "w") as file:
                json.dump(data, file, indent = 6)
            QMessageBox.information(self, "!!!", "Bạn đã đăng kí tài khoản thành công")
 
    def change_to_login(self):
        r_login.show()
        self.close()
 
 
 
class main(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(r"D:\Đặt hàng\SP\app\ui\hom.ui", self)
 
 
app = QApplication(sys.argv)
r_login = login()
r_register = Register()
r_login.show()
r_main = main()
app.exec()
 