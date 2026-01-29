import socket
import json


def send_message(sock, message):
    """发送消息到DeepGTAV服务器"""
    # 先发送消息长度，再发送消息内容
    message_json = json.dumps(message)
    length = len(message_json)
    sock.sendall(length.to_bytes(4, byteorder='little'))
    sock.sendall(message_json.encode('utf-8'))


def generate_vehicle(vehicle_type="blista"):
    """生成指定类型的车辆"""
    # 创建TCP连接
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(('localhost', 8000))

    try:
        # 发送Start消息，指定车辆类型
        start_message = {
            "start": {
                "scenario": {
                    "location": [1015.6, 736.8],  # 生成位置坐标
                    "time": [12, 0],  # 时间设置
                    "weather": "CLEAR",  # 天气设置
                    "vehicle": vehicle_type,  # 指定车辆类型
                    "drivingMode": -1  # -1表示手动驾驶
                },
                "dataset": {
                    "rate": 10,  # 数据发送频率
                    "frame": [320, 160],  # 画面分辨率
                    "vehicles": True,  # 是否返回周围车辆数据
                    "peds": False,  # 是否返回行人数据
                    "throttle": True,  # 是否返回油门数据
                    "brake": True,  # 是否返回刹车数据
                    "steering": True  # 是否返回方向盘数据
                }
            }
        }

        send_message(sock, start_message)
        print(f"已发送生成{vehicle_type}车辆的命令")

        # 可以在这里添加接收服务器返回数据的代码

    finally:
        sock.close()


if __name__ == "__main__":
    # 生成一辆blista车辆
    generate_vehicle("packer")
    # 你也可以生成其他车辆，比如：
    # generate_vehicle("voltic")
    # generate_vehicle("packer")