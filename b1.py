# Lỗi:
# - Sai Naming Convention: Endpoint '/getStudents' chứa động từ, vi phạm chuẩn RESTful.
# - Sai Định dạng phản hồi: API trả về chuỗi String thay vì JSON array thực tế. 
#    FastAPI sẽ hiểu lầm và set Header 'Content-Type: text/plain', khiến Frontend không thể 
#    sử dụng các hàm duyệt mảng nếu không ép kiểu qua JSON.parse().

# Sửa:
# - Đổi HTTP Method sang @app.get() và đổi đường dẫn thành danh từ số nhiều '/students'.
# - Trả thẳng list/dict gốc của Python để FastAPI tự động chuyển đổi sang JSON Array chuẩn xác.

from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/students")
def get_students():
    return students