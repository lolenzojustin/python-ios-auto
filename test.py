        # update value trong file config.env
        self.lineEdit_2.textChanged.connect(lambda: self.updateConfig("lineEdit_2"))
        self.lineEdit_4.textChanged.connect(lambda: self.updateConfig("lineEdit_4"))
        self.lineEdit_3.textChanged.connect(lambda: self.updateConfig("lineEdit_3"))
        self.comboBox.currentIndexChanged.connect(lambda: self.updateConfig("comboBox"))

        # Để load value từ file config.env phục vụ cho việc Gắn value đã lưu ở file config.env lên UI
        self.env_file = "config.env"
        load_dotenv(self.env_file, encoding='utf-8')

        # Gắn value đã lưu ở file config.env
        if os.getenv("MAIL_DOMAIN") != "":
            self.lineEdit_2.setText(os.getenv("MAIL_DOMAIN"))
        if os.getenv("PASSWORD") != "":
            self.lineEdit_4.setText(os.getenv("PASSWORD"))
        if os.getenv("THREADS") != "":
            self.lineEdit_3.setText(os.getenv("THREADS"))
        if os.getenv("MONTH") != "":
            self.comboBox.setCurrentText(os.getenv("MONTH"))

    # Hàm xử lý update value trong file config.env
    def updateConfig(self, text):
        if text == "lineEdit_2":
            set_key(self.env_file, "MAIL_DOMAIN", self.lineEdit_2.text())
        if text == "lineEdit_4":
            set_key(self.env_file, "PASSWORD", self.lineEdit_4.text())
        if text == "THREADS":
            set_key(self.env_file, "THREADS", self.lineEdit_4.text())
        if text == "comboBox":
            set_key(self.env_file, "MONTH", self.comboBox.currentText())