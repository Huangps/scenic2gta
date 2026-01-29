#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import time
import socket
import json
import os
import cv2
import scenic

# 导入所有工具函数
from utils import scenic_2_gta_message_config, receive_image, receive_json

OUTPUT_DIR = "output_data"
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('-l', '--host', default='localhost')
    parser.add_argument('-p', '--port', default=8000)
    parser.add_argument('-sc', '--sc_file', default='examples/hps/1.scenic')
    parser.add_argument('-end', '--end', default='1', help='生成场景数量')
    args = parser.parse_args()

    # 1. 加载脚本
    print(f"加载 Scenic 脚本: {args.sc_file} ...")
    scenario = scenic.scenarioFromFile(args.sc_file,mode2D=True)

    num_scenes = int(args.end)

    # 2. 循环执行任务
    for idx in range(num_scenes):
        print(f"\n[Task {idx + 1}/{num_scenes}] 初始化场景...")

        # --- A. 生成配置 ---
        scene, _ = scenario.generate()
        my_cfg = scenic.simulators.gta.interface.GTA.Config(scene)
        print(f"\n[Task {idx + 1}/{num_scenes}] 完成场景配置生成")


        # 转换配置
        gta_msg = scenic_2_gta_message_config(my_cfg, ego_model="blista")
        #print(gta_msg['start']['scenario']['heading'])

        # 获取预期分辨率 (用于解码图片)
        img_w = gta_msg['start']['dataset']['frame'][0]
        img_h = gta_msg['start']['dataset']['frame'][1]

        # --- B. 网络通信 ---
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(15.0)  # 预热可能需要时间，设置长一点的超时

        try:
            print(f"-> 连接 {args.host}:{args.port}")
            sock.connect((args.host, int(args.port)))

            # 序列化并发送
            msg_bytes = json.dumps(gta_msg).encode('utf-8')
            print(f"-> 发送配置 ({len(msg_bytes)} bytes)")
            sock.sendall(len(msg_bytes).to_bytes(4, 'little'))
            sock.sendall(msg_bytes)

            # --- C. 接收处理 (使用 utils 封装好的函数) ---

            # 1. 接收图片
            image = receive_image(sock, img_w, img_h)
            if image is not None:
                save_path = os.path.join(OUTPUT_DIR, f"scene_{idx}.jpg")
                cv2.imwrite(save_path, image)
                print(f"√ 图片保存: {save_path}")
            else:
                print("x 图片接收失败")

            # 2. 接收 JSON
            data = receive_json(sock)
            if data is not None:
                save_path = os.path.join(OUTPUT_DIR, f"scene_{idx}.json")
                with open(save_path, 'w') as f:
                    json.dump(data, f, indent=2)
                print(f"√ 数据保存: {save_path}")
            else:
                print("x JSON接收失败")

        except ConnectionRefusedError:
            print("!!! 错误: 无法连接。请确保游戏和 DeepGTAV 已启动。")
        except socket.timeout:
            print("!!! 错误: 等待响应超时。")
        except Exception as e:
            print(f"!!! 发生异常: {e}")
        finally:
            sock.close()
            # 冷却时间，防止频繁重置场景导致游戏崩溃
            time.sleep(1.0)

    print("\n所有任务完成。")


if __name__ == '__main__':
    main()