import socket
import json
import time

# --- 配置部分 ---
HOST = 'localhost'
PORT = 8000
SCENARIO_DURATION = 10  # 每个场景运行持续的时间 (秒)
RESET_INTERVAL = 2  # 两次场景之间的间隔时间 (秒)


def send_message(sock, message):
    """发送协议消息"""
    message_json = json.dumps(message)
    length = len(message_json)
    sock.sendall(length.to_bytes(4, byteorder='little'))
    sock.sendall(message_json.encode('utf-8'))


def run_single_scenario(iteration_index):
    """运行单个场景"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        print(f"[{iteration_index}] 正在连接服务器...")
        sock.connect((HOST, PORT))

        # 构建消息 (你可以根据 iteration_index 修改这里的参数，实现每次场景不同)
        start_message = {
            "start": {
                "scenario": {
                    "location": [1015.6, 736.8],
                    "time": [12, 0],
                    "weather": "CLEAR",
                    "vehicle": "blista",
                    "drivingMode": -1,
                    "npcs": [
                        {"model": "bus", "x": 15.0, "y": 0.0, "heading": 0.0},
                        {"model": "voltic", "x": 8.0, "y": -4.0, "heading": 90.0},
                        {"model": "packer", "x": -10.0, "y": 3.0, "heading": 180.0}
                    ]
                },
                "dataset": {
                    "rate": 10,
                    "frame": [320, 160],
                    "vehicles": True,
                    "peds": False,
                    "trafficSigns": False
                }
            }
        }

        send_message(sock, start_message)
        print(f"[{iteration_index}] 场景已生成，运行 {SCENARIO_DURATION} 秒...")

        # 保持连接指定的时间，让场景在游戏中运行
        time.sleep(SCENARIO_DURATION)

    except ConnectionRefusedError:
        print(f"[{iteration_index}] 连接被拒绝 (游戏可能未启动或正在加载)")
    except Exception as e:
        print(f"[{iteration_index}] 发生错误: {e}")
    finally:
        # 关闭连接，这将触发 C++ 端的重置逻辑
        sock.close()
        print(f"[{iteration_index}] 场景结束，连接关闭。")


def run_batch_scenarios(n):
    """循环运行 n 次场景"""
    print(f"开始批量运行任务，共 {n} 次循环")

    for i in range(1, n + 1):
        print(f"\n--- 第 {i}/{n} 次运行 ---")
        run_single_scenario(i)

        if i < n:
            print(f"等待 {RESET_INTERVAL} 秒以重置环境...")
            time.sleep(RESET_INTERVAL)

    print("\n所有任务运行完成。")


if __name__ == "__main__":
    # 设置循环次数，例如 5 次
    N_TIMES = 5
    run_batch_scenarios(N_TIMES)