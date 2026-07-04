from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    valid_statuses = ["PENDING", "SHIPPING", "DELIVERED"]
    if data.status not in valid_statuses:
        raise HTTPException(status_code=400, detail="Invalid status")

    order["status"] = data.status

    return {
        "message": "Cập nhật thành công",
        "data": order
    }


# STT 1  
# Dữ liệu/Endpoint gửi lên: PUT /orders/999/status với body {"status": "SHIPPING"}  
# Kết quả hiện tại: HTTP 200 OK + Body {"statusCode":200,"message":"Cập nhật thành công","data":null}  
# Kết quả đúng mong muốn: HTTP 404 Not Found + Body {"detail":"Order not found"}  
# Lỗi phát hiện: Hệ thống không raise lỗi khi order_id không tồn tại, mà vẫn trả về 200 OK.

# STT 2  
# Dữ liệu/Endpoint gửi lên: PUT /orders/1/status với body {"status": "TRONG_SANG"}  
# Kết quả hiện tại: HTTP 200 OK + Body {"statusCode":200,"message":"Cập nhật thành công","data":{"id":1,"customer_name":"Nguyen Van A","status":"TRONG_SANG"}}  
# Kết quả đúng mong muốn: HTTP 400 Bad Request + Body {"detail":"Invalid status"}  
# Lỗi phát hiện: API chấp nhận trạng thái không hợp lệ, gây crash ở frontend. Lập trình viên cũ xử lý sai bằng return {"error":...} thay vì raise exception.