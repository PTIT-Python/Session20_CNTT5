import logging

logging.basicConfig(
    filename='output.log',       # Lưu log vào file tên là 'my_app.log'
    filemode='a',                # 'a' (append): Ghi tiếp vào cuối file. Dùng 'w' nếu muốn ghi đè từ đầu.
    level=logging.DEBUG,         # Ghi nhận TẤT CẢ các log từ DEBUG trở lên
    format='[%(asctime)s] - [%(levelname)s]: %(message)s', # Định dạng nội dung
    datefmt='%Y-%m-%d %H:%M:%S',  # Định dạng thời gian
    encoding="utf-8"
)

# print("Hello")

# # Comment khối lệnh
# print("World")  # Comment here

# class Animal:
#     def __init__(self):
#         self.__speak = "Wow wow wow"

# animal = Animal()

# print(animal._Animal__speak)

# students = ["A", "B", "C", "D", "E"]
# scores = [90, 40, 20, 50]

# for student, score in zip(students, scores):
#     print(f"Sinh viên {student} đạt {score} điểm")

# def demo():
#     print("abc")
#     raise ValueError("Lỗi gì đó")

# try:
#     user_input = int(input("Nhập vào: "))
#     print(user_input)
#     logging.info(f"Người dùng nhập {user_input}")
        
# except ValueError:
#     print("Nhập vào không hợp lệ")
#     logging.error("Người dùng nhập sai định dạng")

def increase_number(number):
    return number + 10

numbers = [3, 6, 2, 1, 9]

print(list(map(increase_number, numbers)))
    
