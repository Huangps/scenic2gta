import subprocess
import time
import sys


def run_bash_equivalent(sc_file, count):
    # 模拟 for value in $(seq 1 1 $2)
    for value in range(1, int(count) + 1):
        print(value)

        # 模拟 python.exe get_one_img.py -i $value -sc $1
        command = [
            "python.exe",
            "get_one_img.py",
            "-i", str(value),
            "-sc", sc_file
        ]

        try:
            # 执行命令
            subprocess.run(command)
        except Exception as e:
            print(f"Error executing command: {e}")

        # 模拟 sleep 5
        print('############################################')
        time.sleep(10)


if __name__ == "__main__":
    # 检查是否提供了足够的参数，模拟 bash 脚本的 $1 和 $2
    if len(sys.argv) < 3:
        print("用法: python run_get_images.py [场景文件] [数量]")
        print("例如: python run_get_images.py examples/gta/platoonDaytime.sc 25")
    else:
        sc_file_param = sys.argv[1]
        count_param = sys.argv[2]
        run_bash_equivalent(sc_file_param, count_param)


        ### python run_get_images.py examples/gta/platoonDaytime.sc 25