# khởi tạo biến.

# OOP

class ABC:
    def __init__(self):
        # Những variable và hàm được để trong hàm init sẽ được chạy khi mình khởi tạo 1 variable với Data Types là class ABC
        self.test = 1
        self.test2 = 2
        self.pprintABC()
        pass

    def pprintABC(self):
        print(self.test)
        print(self.test2)
        print("Hello")


abc = ABC()
abc.pprintABC()