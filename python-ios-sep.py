# from Ui_UI import Ui_MainWindow
import sys
from PyQt5 import QtGui, QtWidgets
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtWidgets import QTableWidgetItem
from PyQt5.QtWidgets import QFileDialog
from random import randint
from playwright.sync_api import Playwright, sync_playwright, expect
import time
import urllib.request, json
import requests
import threading
import os
import sys
import random
import string
import re
import datetime
import shutil
import uiautomator2 as uc
from adbutils import adb
import ipaddress
import subprocess
from concurrent.futures import ThreadPoolExecutor
from PyQt5.QtWidgets import QWidget, QTableWidgetItem, QLabel, QVBoxLayout, QMessageBox
import tls_client
import DeviceScanner as ds
from urllib.parse import quote
import requests, pathlib
from dotenv import load_dotenv, set_key
import os
# Các câu hỏi
# Nếu màn hình iphone mà tắt thì không scan được để chạy đc
# sao khi thay đổi quy trình code thì luồng chạy ko thay đổi
# 1/Cách để import các thư viện vào demo.js trên autotouch để sử dụng thay vì copy lại hết vào 1s trang code
# 2/ Có cách nào để clear data như androi ko. Để tạo acc xong thì clear data sẽ mở app như mới
# 3/ Cách để click vào text và text này lẫn lộn cùng các text khác hoặc text này nằm trong đoạn text to hơn
# 4/Nếu không có text chỉ có nút hoặc icon thì click thế nào
# 5/ Cách để random text và number + cố định (mail domain)
# 6/ Cách lưu thông tin mail và pass vào file txt mới

# Quy trình truyền dữ liệu từ UI đến thông tin để chạy tool
# Bước 1 Nhập UI (Ví dụ là nhập domain_ui, passwd) -> Nhận giá trị từ lineEdit_3.text().strip(),self.lineEdit_4.text().strip() khi bấm chạy def start
# Bước 2 Ở class chạy từng luồng class MultiThread(QThread): cần truyền các tham số trong đó có acc_information và mail_domain
# Cho domain_ui = mail_domain để khi chạy def start thì sẽ truyền thông số mail_domain chính bằng domain_ui khi nhập trên UI
# Còn passwd_UI thì đẩy vào trường password_acc_info của list acc_info để khi chạy def start thì sẽ truyền thông số acc_information bằng acc_info khi nhập passwd_UI và month_UI khi nhập trên UI
# Bước 3 Cho self.mail_domain = mail_domain và self.acc_information = acc_information trong def __init__ của class MultiThread(QThread): để truyền xuống def uploadFileConfig(self): trong class MultiThread(QThread):
# Bước 4 từ thông số mail_domain để lấy random_mail và acc_information để lấy password_py,month_py dể truyền vào file config.json
# Bước 5 từ file config.json ở bước 4 sẽ lấy mail_js,password_js,month_birthday_config từ config.json
# Bước 6. truyền mail_js,password_js,month_birthday_config truyền vào startProcess và dùng  function start() để lấy mail_js,password_js,month_birthday_config và chạy startProcess luôn
class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1012, 768)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName("gridLayout")
        self.verticalLayout = QtWidgets.QVBoxLayout()
        self.verticalLayout.setObjectName("verticalLayout")
        self.verticalLayout_4 = QtWidgets.QVBoxLayout()
        self.verticalLayout_4.setObjectName("verticalLayout_4")
        self.horizontalLayout_16 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_16.setObjectName("horizontalLayout_16")
        self.horizontalLayout_20 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_20.setObjectName("horizontalLayout_20")
        self.textEdit_5 = QtWidgets.QTextEdit(self.centralwidget)
        self.textEdit_5.setObjectName("textEdit_5")
        self.horizontalLayout_20.addWidget(self.textEdit_5)
        self.horizontalLayout_16.addLayout(self.horizontalLayout_20)
        self.verticalLayout_3 = QtWidgets.QVBoxLayout()
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.lineEdit_12 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_12.setMaximumSize(QtCore.QSize(200, 16777215))
        font = QtGui.QFont()
        font.setPointSize(10)
        font.setBold(True)
        self.lineEdit_12.setFont(font)
        self.lineEdit_12.setObjectName("lineEdit_12")
        self.horizontalLayout_3.addWidget(self.lineEdit_12)
        self.comboBox = QtWidgets.QComboBox(self.centralwidget)
        self.comboBox.setObjectName("comboBox")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.horizontalLayout_3.addWidget(self.comboBox)
        self.verticalLayout_3.addLayout(self.horizontalLayout_3)
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.lineEdit_10 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_10.setMaximumSize(QtCore.QSize(200, 16777215))
        font = QtGui.QFont()
        font.setPointSize(10)
        font.setBold(True)
        self.lineEdit_10.setFont(font)
        self.lineEdit_10.setObjectName("lineEdit_10")
        self.horizontalLayout_2.addWidget(self.lineEdit_10)
        self.lineEdit_11 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_11.setObjectName("lineEdit_11")
        self.horizontalLayout_2.addWidget(self.lineEdit_11)
        self.verticalLayout_3.addLayout(self.horizontalLayout_2)
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.lineEdit_9 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_9.setMaximumSize(QtCore.QSize(200, 16777215))
        font = QtGui.QFont()
        font.setPointSize(10)
        font.setBold(True)
        self.lineEdit_9.setFont(font)
        self.lineEdit_9.setObjectName("lineEdit_9")
        self.horizontalLayout.addWidget(self.lineEdit_9)
        self.lineEdit_13 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_13.setObjectName("lineEdit_13")
        self.horizontalLayout.addWidget(self.lineEdit_13)
        self.verticalLayout_3.addLayout(self.horizontalLayout)
        self.horizontalLayout_16.addLayout(self.verticalLayout_3)
        self.verticalLayout_4.addLayout(self.horizontalLayout_16)
        self.horizontalLayout_15 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_15.setObjectName("horizontalLayout_15")
        self.lineEdit_5 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_5.setMaximumSize(QtCore.QSize(230, 16777215))
        font = QtGui.QFont()
        font.setPointSize(10)
        font.setBold(True)
        self.lineEdit_5.setFont(font)
        self.lineEdit_5.setEchoMode(QtWidgets.QLineEdit.Normal)
        self.lineEdit_5.setCursorPosition(13)
        self.lineEdit_5.setDragEnabled(False)
        self.lineEdit_5.setReadOnly(False)
        self.lineEdit_5.setPlaceholderText("")
        self.lineEdit_5.setObjectName("lineEdit_5")
        self.horizontalLayout_15.addWidget(self.lineEdit_5)
        self.lineEdit_3 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_3.setObjectName("lineEdit_3")
        self.horizontalLayout_15.addWidget(self.lineEdit_3)
        self.verticalLayout_4.addLayout(self.horizontalLayout_15)
        self.horizontalLayout_21 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_21.setObjectName("horizontalLayout_21")
        self.lineEdit_6 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_6.setMaximumSize(QtCore.QSize(230, 16777215))
        font = QtGui.QFont()
        font.setPointSize(10)
        font.setBold(True)
        self.lineEdit_6.setFont(font)
        self.lineEdit_6.setObjectName("lineEdit_6")
        self.horizontalLayout_21.addWidget(self.lineEdit_6)
        self.lineEdit_4 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_4.setObjectName("lineEdit_4")
        self.horizontalLayout_21.addWidget(self.lineEdit_4)
        self.verticalLayout_4.addLayout(self.horizontalLayout_21)
        self.horizontalLayout_8 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_8.setObjectName("horizontalLayout_8")
        self.lineEdit_7 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_7.setMaximumSize(QtCore.QSize(230, 16777215))
        font = QtGui.QFont()
        font.setPointSize(10)
        font.setBold(True)
        self.lineEdit_7.setFont(font)
        self.lineEdit_7.setObjectName("lineEdit_7")
        self.horizontalLayout_8.addWidget(self.lineEdit_7)
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setObjectName("lineEdit")
        self.horizontalLayout_8.addWidget(self.lineEdit)
        self.verticalLayout_4.addLayout(self.horizontalLayout_8)
        self.horizontalLayout_11 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_11.setObjectName("horizontalLayout_11")
        self.lineEdit_8 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_8.setMaximumSize(QtCore.QSize(230, 16777215))
        font = QtGui.QFont()
        font.setPointSize(10)
        font.setBold(True)
        self.lineEdit_8.setFont(font)
        self.lineEdit_8.setObjectName("lineEdit_8")
        self.horizontalLayout_11.addWidget(self.lineEdit_8)
        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_2.setText("")
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.horizontalLayout_11.addWidget(self.lineEdit_2)
        self.verticalLayout_4.addLayout(self.horizontalLayout_11)
        self.verticalLayout.addLayout(self.verticalLayout_4)
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setObjectName("tableWidget")
        self.tableWidget.setColumnCount(5)
        self.tableWidget.setRowCount(0)
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, item)
        item = QtWidgets.QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(4, item)
        self.verticalLayout.addWidget(self.tableWidget)
        self.scanDeviceBtn = QtWidgets.QPushButton(self.centralwidget)
        self.scanDeviceBtn.setObjectName("scanDeviceBtn")
        self.verticalLayout.addWidget(self.scanDeviceBtn)
        self.startBtn = QtWidgets.QPushButton(self.centralwidget)
        self.startBtn.setObjectName("startBtn")
        self.verticalLayout.addWidget(self.startBtn)
        self.gridLayout.addLayout(self.verticalLayout, 0, 0, 1, 1)
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.textEdit_5.setHtml(_translate("MainWindow", "<!DOCTYPE HTML PUBLIC \"-//W3C//DTD HTML 4.0//EN\" \"http://www.w3.org/TR/REC-html40/strict.dtd\">\n"
"<html><head><meta name=\"qrichtext\" content=\"1\" /><meta charset=\"utf-8\" /><style type=\"text/css\">\n"
"p, li { white-space: pre-wrap; }\n"
"hr { height: 1px; border-width: 0; }\n"
"li.unchecked::marker { content: \"\\2610\"; }\n"
"li.checked::marker { content: \"\\2612\"; }\n"
"</style></head><body style=\" font-family:\'Segoe UI\'; font-size:9pt; font-weight:400; font-style:normal;\">\n"
"<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><br /></p>\n"
"<p align=\"center\" style=\"-qt-paragraph-type:empty; margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px; font-size:18pt; font-weight:700;\"><br /></p>\n"
"<p align=\"center\" style=\" margin-top:0px; margin-bottom:0px; margin-left:0px; margin-right:0px; -qt-block-indent:0; text-indent:0px;\"><span style=\" font-size:18pt; font-weight:700; color:#0055ff;\">TOOL AUTO IOS TỪ MINH THẮNG</span></p></body></html>"))
        self.lineEdit_12.setText(_translate("MainWindow", "Tháng Sinh Nhật :"))
        self.comboBox.setItemText(0, _translate("MainWindow", "Jan"))
        self.comboBox.setItemText(1, _translate("MainWindow", "Feb"))
        self.comboBox.setItemText(2, _translate("MainWindow", "Mar"))
        self.comboBox.setItemText(3, _translate("MainWindow", "Apr"))
        self.comboBox.setItemText(4, _translate("MainWindow", "May"))
        self.comboBox.setItemText(5, _translate("MainWindow", "Jun"))
        self.comboBox.setItemText(6, _translate("MainWindow", "Jul"))
        self.comboBox.setItemText(7, _translate("MainWindow", "Aug"))
        self.comboBox.setItemText(8, _translate("MainWindow", "Sep"))
        self.comboBox.setItemText(9, _translate("MainWindow", "Oct"))
        self.comboBox.setItemText(10, _translate("MainWindow", "Nov"))
        self.comboBox.setItemText(11, _translate("MainWindow", "Dec"))
        self.lineEdit_10.setText(_translate("MainWindow", "Name Devices :"))
        self.lineEdit_9.setText(_translate("MainWindow", "Khác :"))
        self.lineEdit_5.setText(_translate("MainWindow", "Mail Domail :"))
        self.lineEdit_6.setText(_translate("MainWindow", "Mật Khẩu : "))
        self.lineEdit_7.setText(_translate("MainWindow", "Api Captra :"))
        self.lineEdit_8.setText(_translate("MainWindow", "Khác :"))
        item = self.tableWidget.horizontalHeaderItem(0)
        item.setText(_translate("MainWindow", "Name device"))
        item = self.tableWidget.horizontalHeaderItem(1)
        item.setText(_translate("MainWindow", "Email"))
        item = self.tableWidget.horizontalHeaderItem(2)
        item.setText(_translate("MainWindow", "Mật khẩu"))
        item = self.tableWidget.horizontalHeaderItem(3)
        item.setText(_translate("MainWindow", "Tháng Sinh Nhật"))
        item = self.tableWidget.horizontalHeaderItem(4)
        item.setText(_translate("MainWindow", "Trạng thái"))
        self.scanDeviceBtn.setText(_translate("MainWindow", "Scan Device"))
        self.startBtn.setText(_translate("MainWindow", "Bắt Đầu"))




class MultiThread(QThread):
    record = pyqtSignal(object, object, object, object, object, object)
    
    def __init__(self, index, namedevice, acc_information,mail_domain):
        super().__init__()
        self.index = index
        self.namedevice = namedevice
        self.acc_information = acc_information
        self.mail_domain = mail_domain
        self._stop = False 
    def uploadFileConfig(self):
        # email random theo domain từ UI
        local_part = ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(6))
        random_mail = f"{local_part}@{self.mail_domain}"

        # lấy mật khẩu & tháng sinh từ acc_information do Manager truyền xuống
        password_py  = self.acc_information.get("password_acc_info", "thang123")
        #  12341234 là gì câu hỏi 2
        month_py     = self.acc_information.get("month_birthday_acc_info", "Jan")
        # // đây chỉ có 1 còn trong autotouch trên web sẽ có 2 ( ví dụ random_mail có 2 cái nhưng ở đây config.json chỉ có 1)
        print("random_mail là",random_mail)

        config = {
            "mail_config": random_mail,          # để demoSep.js đọc dùng
            "password_config": password_py,
            "month_birthday_config": month_py
        }
        with open("config.json", "w") as file:
        # with open("data\\Device\\" + self.namedevice + "\\config.json", "w") as file:
            json.dump(config, file, indent=2)
        url = f"http://{self.namedevice}:8080/file/upload?path=%2F%2Fconfig.json"

        payload = {}
        files=[
        ('file',('config.json',open('config.json','rb'),'text/plain'))
        ]
        headers = {
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'vi-VN,vi;q=0.9,fr-FR;q=0.8,fr;q=0.7,en-US;q=0.6,en;q=0.5',
        'Connection': 'keep-alive',
        'Origin': 'http://d.autotouch.net',
        'Referer': 'http://d.autotouch.net/',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
        }

        response = requests.request("POST", url, headers=headers, data=payload, files=files)
    def run(self):
        # hiển thị trước thông tin nhập từ UI
        self.record.emit(
            self.index, self.namedevice,
            self.acc_information.get("email_acc_info", ""),
            self.acc_information.get("password_acc_info", ""),
            self.acc_information.get("month_birthday_acc_info", ""),
            "Starting"
        )
        self.CreateAcc()
        # self.Logout()
    
    def CreateAcc(self):
        self.deleteFileConfig()
        time.sleep(1)
        self.uploadFileConfig()
        time.sleep(1)
        self.deleteFileStatus()
        time.sleep(1)
        self.uploadFileStatus()
        time.sleep(1)
        url = f"http://{self.namedevice}:8080/control/start_playing?path=/demoSep.js"
        # url = f"http://{self.namedevice}:8080/control/start_playing?path=%2F%2Fdemo.js"
        time.sleep(1)
        response = requests.get(url)
        time.sleep(1)
        isNotComplete = True
        while(isNotComplete):
            url = f"http://{self.namedevice}:8080/file/content?path=%2Fstatus.txt"

            payload = {}
            headers = {
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'vi-VN,vi;q=0.9,fr-FR;q=0.8,fr;q=0.7,en-US;q=0.6,en;q=0.5',
            'Connection': 'keep-alive',
            'Origin': 'http://d.autotouch.net',
            'Referer': 'http://d.autotouch.net/',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
            }

            response = requests.request("GET", url, headers=headers, data=payload)
            content = response.json()["content"]
            if "Complete" in content:
                parts = content.split('|')
                mail_Complete = parts[1].strip() if len(parts) > 1 else ""
                # lưu random_mail ở đây
                # lưu email ở đây

                print(mail_Complete)
                # lưu ra file txt (mỗi mail một dòng)
                with open("mail_complete.txt", "a", encoding="utf-8") as f:
                    f.write(mail_Complete + "\n")
                    # === CẬP NHẬT LẠI DÒNG TRÊN BẢNG ===
                self.acc_information["email_acc_info"] = mail_Complete
                self.record.emit(
                    self.index,
                    self.namedevice,
                    self.acc_information["email_acc_info"],
                    self.acc_information["password_acc_info"],
                    self.acc_information["month_birthday_acc_info"],
                    "Complete"
                )
                


                isNotComplete = False



            else:
                self.record.emit(self.index, self.namedevice, self.acc_information["email_acc_info"], self.acc_information["password_acc_info"], self.acc_information["month_birthday_acc_info"], content)
                print(content)
            time.sleep(1)
        self.deleteFileConfig()
        self.deleteFileStatus()
        self.uploadFileStatus()
    def getMail(self):
        try:
            with open("mail.txt", "r", encoding="utf-8") as f:
                mails = [line.strip() for line in f.readlines() if line.strip()]
            if not mails:
                print("⚠️ Không có mail trong mail.txt")
                return None
                
            mail = mails[0]  # lấy mail đầu tiên
            # xóa mail đã dùng khỏi file
            with open("mail.txt", "w", encoding="utf-8") as f:
                f.writelines("\n".join(mails[1:]))
                
            return mail
        except Exception as e:
                print(f"Lỗi đọc mail.txt: {e}")
                return None

    def uploadFileMail(self):
        url = f"http://{self.namedevice}:8080/file/upload?path=%2F%2Fmail.txt"

        payload = {}
        files=[
        ('file',('mail.txt',open('mail.txt','rb'),'text/plain'))
        ]
        headers = {
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'vi-VN,vi;q=0.9,fr-FR;q=0.8,fr;q=0.7,en-US;q=0.6,en;q=0.5',
        'Connection': 'keep-alive',
        'Origin': 'http://d.autotouch.net',
        'Referer': 'http://d.autotouch.net/',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
        }

        response = requests.request("POST", url, headers=headers, data=payload, files=files)
    
    def uploadFileStatus(self):
        url = f"http://{self.namedevice}:8080/file/upload?path=%2F%2Fstatus.txt"

        payload = {}
        files=[
        ('file',('status.txt',open('status.txt','rb'),'text/plain'))
        ]
        headers = {
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'vi-VN,vi;q=0.9,fr-FR;q=0.8,fr;q=0.7,en-US;q=0.6,en;q=0.5',
        'Connection': 'keep-alive',
        'Origin': 'http://d.autotouch.net',
        'Referer': 'http://d.autotouch.net/',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
        }

        response = requests.request("POST", url, headers=headers, data=payload, files=files)
    
    def deleteFileStatus(self):
        url = f"http://{self.namedevice}:8080/file/delete?path=%2Fstatus.txt"

        payload = {}
        headers = {
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'vi-VN,vi;q=0.9,fr-FR;q=0.8,fr;q=0.7,en-US;q=0.6,en;q=0.5',
        'Connection': 'keep-alive',
        'Origin': 'http://d.autotouch.net',
        'Referer': 'http://d.autotouch.net/',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
        }

        response = requests.request("GET", url, headers=headers, data=payload)
    
    def deleteFileConfig(self):
        url = f"http://{self.namedevice}:8080/file/delete?path=%2Fconfig.json"

        payload = {}
        headers = {
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'vi-VN,vi;q=0.9,fr-FR;q=0.8,fr;q=0.7,en-US;q=0.6,en;q=0.5',
        'Connection': 'keep-alive',
        'Origin': 'http://d.autotouch.net',
        'Referer': 'http://d.autotouch.net/',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36'
        }

        response = requests.request("GET", url, headers=headers, data=payload)
    def Logout(self):
        print("Log out")
    
    def stop(self):
        """Yêu cầu dừng mềm."""
        self._stop = True      # báo cho vòng lặp thoát
        # nếu cần, cho thread có thời gian thoát:
        self.wait(3000)        # chờ tối đa 3s cho run() kết thúc (tùy bạn)

# class DeviceScanner(QThread):
#     finished = pyqtSignal(list)

#     def __init__(self, iphost):
#         super().__init__()
#         self.network = ipaddress.ip_network(f"{iphost}.0/24", strict=False)
#         self.iphost = iphost
#         self.ipaddress = []

#     def getDataIP(self):
#         # ⚠️ Thay dải mạng theo router nhà bạn (ví dụ: 192.168.1.0/24 hoặc 192.168.0.0/24)
    
#         print("🔍 Đang quét mạng WiFi...")
#         alive_hosts = []
#         with ThreadPoolExecutor(max_workers=100) as executor:
#             for result in executor.map(self.ping, self.network.hosts()):
#                 if result:
#                     alive_hosts.append(result)
#         print("\n📡 Danh sách IP online:")
#         print(alive_hosts)
#         self.ipaddress = alive_hosts
        

#     def ping(self, ip):
#         ip_str = str(ip)
#         result = subprocess.run(
#             ["ping", "-n", "1", "-w", "200", ip_str],   # Windows
#             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
#         )
#         if result.returncode == 0:
#             return ip_str
#         return None

#     def run(self):
#         self.getDataIP()
#         devices = []
#         for i in self.ipaddress:
#             try:
#                 session = tls_client.Session(client_identifier="chrome_120", random_tls_extension_order=True)
#                 url = f"http://{i}:8080"
#                 response = session.get(url, timeout_seconds=3)
#                 print(response.text)
#                 if f'd.autotouch.net' in response.text:
#                     devices.append(f"{i}")
#             except:
#                 pass
#         self.finished.emit(devices)

class Manager(QtWidgets.QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.threads = []
        self.device = []
        self.msg = QMessageBox(self)
        self.startBtn.clicked.connect(self.start)
        self.scanDeviceBtn.clicked.connect(self.start_scan)

        # update value trong file config.env
        self.lineEdit_3.textChanged.connect(lambda: self.updateConfig_env("lineEdit_3"))
        self.lineEdit_4.textChanged.connect(lambda: self.updateConfig_env("lineEdit_4"))
        self.lineEdit_11.textChanged.connect(lambda: self.updateConfig_env("THREADS"))
        self.comboBox.currentIndexChanged.connect(lambda: self.updateConfig_env("comboBox"))

        # Để load value từ file config.env phục vụ cho việc Gắn value đã lưu ở file config.env lên UI
        self.env_file = "config.env"
        load_dotenv(self.env_file, encoding='utf-8')

        # Gắn value đã lưu ở file config.env
        if os.getenv("MAIL_DOMAIN_ENV") != "":
            self.lineEdit_3.setText(os.getenv("MAIL_DOMAIN_ENV"))
        if os.getenv("PASSWORD_ENV") != "":
            self.lineEdit_4.setText(os.getenv("PASSWORD_ENV"))
        if os.getenv("THREADS_ENV") != "":
            self.lineEdit_11.setText(os.getenv("THREADS_ENV"))
        if os.getenv("MONTH_ENV") != "":
            self.comboBox.setCurrentText(os.getenv("MONTH_ENV"))


    # Hàm xử lý update value trong file config.env
    def updateConfig_env(self, text):
        if text == "lineEdit_3":
            set_key(self.env_file, "MAIL_DOMAIN_ENV", self.lineEdit_3.text()) 
        # Khi text == "lineEdit_3" → ghi giá trị đang gõ ở self.lineEdit_3 vào khóa MAIL_DOMAIN_ENV.
        if text == "lineEdit_4":
            set_key(self.env_file, "PASSWORD_ENV", self.lineEdit_4.text())
        if text == "THREADS":
            set_key(self.env_file, "THREADS_ENV", self.lineEdit_11.text())
        if text == "comboBox":
            set_key(self.env_file, "MONTH_ENV", self.comboBox.currentText())
    def start(self):
        device_list = []
        if not self.device:
            QMessageBox.warning(self, "Chưa có thiết bị", "Hãy Scan Device trước.")
            return
            # === LẤY GIÁ TRỊ TỪ UI ===
        domain_UI = self.lineEdit_3.text().strip()        # ô nhập sau label "Mail Domail :"
        passwd_UI = self.lineEdit_4.text().strip()        # ô nhập sau label "Mật Khẩu :"
        month_UI  = self.comboBox.currentText().strip()   # "Jan", "Feb", ...
        if not domain_UI:
            domain_UI = "lolenzo.com"  # fallback hợp lý nếu bạn để trống
        # acc_information_list = [
        #     {
        #         "email": "vavooasivc1@gmail.com",
        #         "password": "12341234",
        #         "month_birthday": "Dec"
        #     },
        #     {
        #         "email": "vavooasivc2@gmail.com",
        #         "password": "12341234",
        #         "month_birthday": "Jan"
        #     },
        #     {
        #         "email": "vavooasivc3@gmail.com",
        #         "password": "12341234",
        #         "month_birthday": "Feb"
        #     },{
        #         "email": "vavooasivc4@gmail.com",
        #         "password": "12341234",
        #         "month_birthday": "May"
        #     }
        # ]
        print(self.device)
        self.tableWidget.setRowCount(len(self.device))
        for i in range(0, len(self.device)):
            acc_info = {
            "email_acc_info": "",                     # sẽ cập nhật sau khi script trả "Complete|email"
            "password_acc_info": passwd_UI,
            "month_birthday_acc_info": month_UI
            }
            thread = MultiThread(index=i,namedevice=self.device[i],acc_information=acc_info,mail_domain=domain_UI,) # khởi tạo 1 thread với Data Type là class MultiThread
            thread.record.connect(self.write_data) # chỉ là lệnh để connect tới UI để update thông tin lên UI
            self.threads.append(thread) # Thêm thread mới tạo vào trong mảng threads tổng để quản lý 
            thread.start() # Bắt đầu chạy thread vừa tạo.
            time.sleep(2)
    def start_scan(self):  # Hàm bắt đầu quét thiết bị trong mạng LAN
        iphost = "192.168.1"  # Dải IP cơ bản để quét (mạng LAN cùng lớp địa chỉ)
        # Hiện thông báo chờ
        self.msg.setWindowTitle("Đang tìm thiết bị...")  # Đặt tiêu đề cửa sổ thông báo
        self.msg.setText("Đang quét mạng LAN để tìm thiết bị...\nVui lòng đợi.")  # Nội dung hiển thị trong hộp thoại
        self.msg.setStandardButtons(QMessageBox.Ok)  # Tạo nút OK trong hộp thoại
        ok_button = self.msg.button(QMessageBox.Ok)  # ✅ Lấy đối tượng nút OK để thao tác
        ok_button.setEnabled(False)  # Vô hiệu hóa nút OK tạm thời để người dùng không bấm khi đang quét
        self.msg.show()  # Hiển thị hộp thoại thông báo trên giao diện

        # Khởi động thread tìm kiếm
        self.thread = ds.DeviceScanner(iphost=iphost)  # Tạo luồng (thread) quét thiết bị dựa theo dải IP
        self.thread.finished.connect(self.scan_finished)  # Khi luồng kết thúc sẽ gọi hàm scan_finished()
        self.thread.start()  # Bắt đầu chạy luồng quét thiết bị

    def scan_finished(self, result):  # Hàm xử lý sau khi quét xong
        print(result)  # In ra kết quả danh sách IP tìm được
        deviceliststr = ""  # Chuỗi lưu danh sách thiết bị
        self.device = result  # Lưu danh sách thiết bị vào biến self.device để dùng về sau
        
        # (Phần này bị comment) – Dùng để nối danh sách IP thành chuỗi nhiều dòng rồi hiển thị trong ô text
        # for i in result:
        #     index = result.index(i)
        #     if index + 1 == len(result):
        #         deviceliststr = deviceliststr + i
        #     else:
        #         deviceliststr = deviceliststr + i + "\n"
        # self.deviceListPlainTextEdit.setPlainText(deviceliststr)

        self.msg.setWindowTitle("Đã tìm xong thiết bị")  # Cập nhật lại tiêu đề thông báo khi quét xong
        self.msg.setText("Đã tìm xong và kết nối thiết bị")  # Thay đổi nội dung hộp thoại khi hoàn tất
        ok_button = self.msg.button(QMessageBox.Ok)  # ✅ Lấy lại nút OK
        ok_button.setEnabled(True)  # Kích hoạt lại nút OK để người dùng có thể bấm đóng hộp thoại

    def stopThread(self):
        for i in range(0, len(self.threads)):
            self.threads[i].stop()
        self.threads = []

    def write_data(self, i, device, email, password, month_birthday, status):
        self.tableWidget.setItem(i, 0, QTableWidgetItem(str(device)))
        self.tableWidget.setItem(i, 1, QTableWidgetItem(str(email)))
        self.tableWidget.setItem(i, 2, QTableWidgetItem(str(password)))
        self.tableWidget.setItem(i, 3, QTableWidgetItem(str(month_birthday)))
        self.tableWidget.setItem(i, 4, QTableWidgetItem(str(status)))


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = Manager()
    window.show()
    sys.exit(app.exec_())