import os
import subprocess
import shutil
import argparse
from pathlib import Path


def run_batch():
    parser = argparse.ArgumentParser(description="批量运行 get_one_img.py 并管理输出结果")
    parser.add_argument('-sc', '--sc_file', default='examples/gta/threeCars.sc', help='Scenic 脚本路径')
    parser.add_argument('-l', '--host', default='localhost')
    parser.add_argument('-p', '--port', default='8000')
    args = parser.parse_args()

    # 1. 提取 Scenic 脚本名称作为前缀 (例如: threeCars)
    sc_name_prefix = Path(args.sc_file).stem
    output_dir = "output_data"

    # 定义 get_one_img.py 默认生成的临时文件名
    temp_img = os.path.join(output_dir, "scene_0.jpg")
    temp_json = os.path.join(output_dir, "scene_0.json")

    print(f"开始批量采集任务，Scenic 脚本: {args.sc_file}")
    print("-" * 50)

    # 2. 循环运行 11 次
    for i in range(11):
        print(f"\n正在执行第 {i} 次采集 (总计 11 次)...")

        # 构造执行命令
        cmd = [
            "python", "get_one_img.py",
            "--host", args.host,
            "--port", str(args.port),
            "--sc_file", args.sc_file,
            "--end", "1"
        ]

        # 调用现有的 get_one_img.py
        result = subprocess.run(cmd)

        if i == 0:
            # 3. 第一次运行：删除输出结果
            print(">>> 丢弃第一次采集结果 (预热/初始化)...")
            if os.path.exists(temp_img): os.remove(temp_img)
            if os.path.exists(temp_json): os.remove(temp_json)
        else:
            # 4. 后续 10 次运行：重命名文件
            # 目标文件名: 例如 threeCars_1.jpg, threeCars_1.json
            final_img = os.path.join(output_dir, f"{sc_name_prefix}_{i}.jpg")
            final_json = os.path.join(output_dir, f"{sc_name_prefix}_{i}.json")

            if os.path.exists(temp_img):
                shutil.move(temp_img, final_img)
                print(f"√ 已重命名图片: {final_img}")

            if os.path.exists(temp_json):
                shutil.move(temp_json, final_json)
                print(f"√ 已重命名数据: {final_json}")

    print("\n" + "=" * 50)
    print(f"所有任务完成！有效的 10 组结果已保存至 {output_dir} 目录。")


if __name__ == "__main__":
    run_batch()