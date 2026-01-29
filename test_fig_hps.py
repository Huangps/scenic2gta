import socket
import json
import numpy as np
import cv2
import os
import time
import struct

# --- 基础配置 ---
HOST = 'localhost'
PORT = 8000
OUTPUT_DIR = "dataset_debug"
# 建议使用标准分辨率，如 1280x720, 1920x1080 (这些宽度*3 刚好能被4整除，不会有Padding问题)
IMG_WIDTH = 1920
IMG_HEIGHT = 1200

if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)


def recv_all(sock, n):
    """辅助函数：接收指定长度的数据，带有超时和错误处理"""
    data = b''
    start_time = time.time()
    while len(data) < n:
        try:
            # 每次尝试接收剩余数据
            packet = sock.recv(n - len(data))
            if not packet:
                # 对方关闭了连接
                return None
            data += packet
        except socket.timeout:
            print("错误: 接收数据超时！")
            return None
        except Exception as e:
            print(f"错误: 接收异常 {e}")
            return None
    return data


def capture_single_frame(scenario_config, file_prefix):
    print(f"\n--- 开始任务: {file_prefix} ---")
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(5.0)  # 设置5秒超时，防止卡死

    try:
        print(f"1. 正在连接服务器 {HOST}:{PORT}...")
        sock.connect((HOST, PORT))
        print("   -> 连接成功！")

        # 构建完整的消息
        start_message = {
            "start": {
                "scenario": scenario_config,
                "dataset": {
                    "rate": 10,
                    "frame": [IMG_WIDTH, IMG_HEIGHT],
                    "vehicles": True,
                    "peds": True,
                    "trafficSigns": False,
                    #"direction": False,
                    "throttle": True,
                    "brake": True,
                    "steering": True
                }
            }
        }

        # 发送配置
        msg_str = json.dumps(start_message)
        print(f"2. 发送配置命令 (长度: {len(msg_str)} bytes)...")
        sock.sendall(len(msg_str).to_bytes(4, byteorder='little'))
        sock.sendall(msg_str.encode('utf-8'))

        print("3. 等待接收数据...")

        # --- A. 接收图片长度 ---
        img_len_data = recv_all(sock, 4)
        if not img_len_data:
            print("错误: 未收到图片长度数据，连接可能已断开。")
            return
        img_len = int.from_bytes(img_len_data, byteorder='little')
        print(f"   -> 收到图片数据长度: {img_len} bytes")

        if img_len > 0:
            # --- B. 接收图片内容 ---
            img_raw = recv_all(sock, img_len)
            if not img_raw or len(img_raw) != img_len:
                print(f"错误: 图片数据接收不完整 (期望 {img_len}, 实际 {len(img_raw) if img_raw else 0})")
                return

            # --- 关键修复：处理字节对齐/Padding ---
            # C++ 端的长度计算公式是: ((width * 3 + 3) / 4 * 4) * height
            # 这意味着每行可能会有额外的填充字节
            expected_stride = ((IMG_WIDTH * 3 + 3) // 4) * 4
            expected_total_size = expected_stride * IMG_HEIGHT

            if len(img_raw) != expected_total_size:
                print(f"警告: 数据长度 ({len(img_raw)}) 与计算步长 ({expected_total_size}) 不匹配，尝试直接解析...")

            try:
                # 1. 先转为 flat uint8 数组
                img_array = np.frombuffer(img_raw, dtype=np.uint8)

                # 2. 按 (Height, Stride) 重塑，这里的 Stride 包含了 Padding
                img_array = img_array.reshape((IMG_HEIGHT, expected_stride))

                # 3. 裁剪掉 Padding (只取前 Width * 3 列)
                img_array = img_array[:, :IMG_WIDTH * 3]

                # 4. 最后重塑为标准的 (H, W, 3)
                image = img_array.reshape((IMG_HEIGHT, IMG_WIDTH, 3))

                # 保存图片
                img_path = os.path.join(OUTPUT_DIR, f"{file_prefix}.jpg")
                cv2.imwrite(img_path, image)
                print(f"   -> 图片已保存: {img_path}")

            except Exception as e:
                print(f"错误: 图像解析失败! {e}")
                return

        # --- C. 接收 JSON 长度 ---
        json_len_data = recv_all(sock, 4)
        if not json_len_data: return
        json_len = int.from_bytes(json_len_data, byteorder='little')
        print(f"   -> 收到 JSON 数据长度: {json_len} bytes")

        # --- D. 接收 JSON ---
        if json_len > 0:
            json_raw = recv_all(sock, json_len)
            labels = json.loads(json_raw.decode('utf-8'))

            json_path = os.path.join(OUTPUT_DIR, f"{file_prefix}.json")
            with open(json_path, "w") as f:
                json.dump(labels, f, indent=2)
            print(f"   -> JSON 已保存: {json_path}")

    except ConnectionRefusedError:
        print("\n!!! 错误: 无法连接到游戏 !!!")
        print("请检查：")
        print("1. GTA V 游戏是否已经完全启动并进入了故事模式？")
        print("2. DeepGTAV.asi 是否已放入游戏目录？")
        print("3. ScriptHookV.dll 和 dinput8.dll 是否已安装？")
    except Exception as e:
        print(f"\n!!! 未知错误: {e} !!!")
        import traceback
        traceback.print_exc()
    finally:
        sock.close()
        print("   -> 连接已断开")
        time.sleep(1.0)  # 等待游戏端重置


def run_batch_process():
    # 测试场景
    scenarios = [
        {
            "location": [1015.6, 736.8],
            "time": [12, 0],
            "weather": "CLEAR",
            "vehicle": "blista",
            "drivingMode": -1,
            "npcs": []
        }
    ]

    for i, config in enumerate(scenarios):
        capture_single_frame(config, f"debug_scene_{i + 1:03d}")


if __name__ == "__main__":
    run_batch_process()