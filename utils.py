# -*- coding: utf-8 -*-
import socket
import json
import numpy as np


# ===========================
# 底层网络辅助函数
# ===========================

def recv_all(sock, n):
    """
    确保接收完指定长度 n 的数据。
    """
    data = b''
    while len(data) < n:
        try:
            packet = sock.recv(n - len(data))
            if not packet:
                return None
            data += packet
        except socket.timeout:
            return None
        except Exception as e:
            print(f"Socket error: {e}")
            return None
    return data


# ===========================
# 数据处理逻辑函数
# ===========================

def scenic_2_gta_message_config(scenic_cfg, ego_model="blista", dataset_options=None):
    """
    将 Scenic 配置转换为 DeepGTAV 协议格式 (无需改动，保持原有逻辑)
    """
    # 1. 解析主角
    ego_loc = scenic_cfg.location
    #print("location x y :",scenic_cfg.location[0],scenic_cfg.location[1])
    ego_heading = getattr(scenic_cfg, 'view_heading', -1.0)



    # 2. 解析 NPC
    gta_npcs = []
    if hasattr(scenic_cfg, 'vehicles') and scenic_cfg.vehicles:
        for v in scenic_cfg.vehicles:
            v_loc = getattr(v, 'location_offset', None) or getattr(v, 'position', [0, 0, 0])

            npc_data = {
                "model": str(getattr(v, 'model', 'blista')),
                "x": v_loc[0] - ego_loc[0],
                "y": v_loc[1] - ego_loc[1],
                "heading": float(getattr(v, 'heading', 0.0))
            }
            gta_npcs.append(npc_data)

    # 3. 默认配置   传回数据
    if dataset_options is None:
        dataset_options = {
            "rate": 10, "frame": [1920, 1080],
            "vehicles": True,  #  车辆标注数据
            "peds": False,
            "trafficSigns": False,
            "throttle": False,
            "brake": False,
            "steering": False,
            "speed": False,
            "yawRate": False,
            "location": True,
            "time": False,
            "classID": False,
            "drivingMode": False,
            "cam": True  # ego heaing  or  cam heading
        }

    return {
        "start": {
            "scenario": {
                "location": [ego_loc[0], ego_loc[1]],
                "time": scenic_cfg.time,
                "weather": str(scenic_cfg.weather),
                "vehicle": 'blista', # 固定ego model
                "heading": ego_heading,
                "drivingMode":-1,
                "npcs": gta_npcs
            },
            "dataset": dataset_options
        }
    }


def _process_raw_image_bytes(img_raw, width, height):
    """
    (内部函数) 处理 C++ 传来的 4字节对齐图像数据
    """
    expected_stride = ((width * 3 + 3) // 4) * 4
    img_array = np.frombuffer(img_raw, dtype=np.uint8)

    try:
        img_array = img_array.reshape((height, expected_stride))
        img_array = img_array[:, :width * 3]  # 去除 Padding
        return img_array.reshape((height, width, 3))
    except ValueError:
        print(f"图像数据解析错误: 预期 {height * expected_stride} 字节, 实际 {len(img_raw)} 字节")
        return None


# ===========================
# 高层接收接口 (新增)
# ===========================

def receive_image(sock, width, height):
    """
    从 Socket 接收并解析图片。

    流程: 接收4字节长度 -> 接收图片字节流 -> 转换为 Numpy 数组
    返回: Numpy Array (H, W, 3) 或 None
    """
    # 1. 接收长度头
    len_data = recv_all(sock, 4)
    if not len_data:
        print("未收到图片长度头")
        return None

    img_len = int.from_bytes(len_data, byteorder='little')
    print(f"<- 图片流长度: {img_len}")

    if img_len <= 0:
        return None

    # 2. 接收数据体
    img_raw = recv_all(sock, img_len)
    if not img_raw:
        print("图片数据接收不完整")
        return None

    # 3. 转换格式
    return _process_raw_image_bytes(img_raw, width, height)


def receive_json(sock):
    """
    从 Socket 接收并解析 JSON 数据。

    流程: 接收4字节长度 -> 接收 JSON 字符串 -> 解析为 Dict
    返回: Dict 或 None
    """
    # 1. 接收长度头
    len_data = recv_all(sock, 4)
    if not len_data:
        # 有时候如果没有数据返回，这里可能会超时或为空，视作正常结束
        return None

    json_len = int.from_bytes(len_data, byteorder='little')
    print(f"<- JSON流长度: {json_len}")

    if json_len <= 0:
        return None

    # 2. 接收数据体
    json_raw = recv_all(sock, json_len)
    if not json_raw:
        return None

    # 3. 解析 JSON
    try:
        return json.loads(json_raw.decode('utf-8'))
    except json.JSONDecodeError as e:
        print(f"JSON 解析失败: {e}")
        return None