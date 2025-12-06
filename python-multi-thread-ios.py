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

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1300, 822)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName("gridLayout")
        self.verticalLayout = QtWidgets.QVBoxLayout()
        self.verticalLayout.setObjectName("verticalLayout")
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
    def __init__(self, index, namedevice, acc_information):
        super().__init__()
        self.index = index
        self.namedevice = namedevice
        self.acc_information = acc_information

    def uploadFileConfig(self):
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
        self.record.emit(self.index, self.namedevice, self.acc_information["email"], self.acc_information["password"], self.acc_information["month_birthday"], "Sẵn sàng")
        self.CreateAcc()
        # self.Logout()
    
    def CreateAcc(self):
        self.uploadFileConfig()
        url = f"http://{self.namedevice}:8080/control/start_playing?path=/demoFb.js"
        # url = f"http://{self.namedevice}:8080/control/start_playing?path=%2F%2Fdemo.js"

        response = requests.get(url)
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
            if content == "Complete":
                isNotComplete = False
            elif content == "Get Mail":
                mail = self.getMail()  # lấy 1 email từ mail.txt (nguồn)

                if mail:
                    # tạo file tạm chỉ chứa email này để upload lên thiết bị
                    with open("mail_upload.txt", "w", encoding="utf-8") as f:
                        f.write(mail)

                    print(f"📩 Đã chọn mail: {mail}")
                    # upload file mail_upload.txt lên thiết bị
                    self.uploadFileMail()
                    return mail
                else:
                    print("⚠️ Không còn mail để sử dụng!")
# mail.txt (nhiều email, PC)
#         ↓ đọc dòng đầu tiên
#         ↓ xóa dòng đầu khỏi mail.txt
#         ↓ ghi vào mail_upload.txt (1 dòng)
#         ↓ upload lên thiết bị thành mail.txt những đã thiếu dòng mail vừa lấy và xóa


            else:
                self.record.emit(self.index, self.namedevice, self.acc_information["email"], self.acc_information["password"], self.acc_information["month_birthday"], content)
                print(content)
            time.sleep(1)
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
        ('file',('mail.txt',open('mail_upload.txt','rb'),'text/plain'))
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
    
    def Logout(self):
        print("Log out")
    
    def stop(self):
        self.terminate()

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

    def start(self):
        device_list = []
        acc_information_list = [
            {
                "email": "vavooasivc1@gmail.com",
                "password": "12341234",
                "month_birthday": "Dec"
            },
            {
                "email": "vavooasivc2@gmail.com",
                "password": "12341234",
                "month_birthday": "Jan"
            },
            {
                "email": "vavooasivc3@gmail.com",
                "password": "12341234",
                "month_birthday": "Feb"
            },{
                "email": "vavooasivc4@gmail.com",
                "password": "12341234",
                "month_birthday": "May"
            }
        ]
        print(self.device)
        self.tableWidget.setRowCount(len(self.device))
        for i in range(0, len(self.device)):
            thread = MultiThread(index=i,namedevice=self.device[i],acc_information=acc_information_list[i]) # khởi tạo 1 thread với Data Type là class MultiThread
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