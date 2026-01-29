import subprocess
import time
import os

# ================= 配置区域 =================
# 请将这里的路径替换为你电脑上真实的 .scenic 文件路径
SC_PATH = r"D:\Scenic-main\scenic2gta\examples\gta\platoonDaytime.sc"

COUNT = 3  # 你想要生成的图片总数
SLEEP_TIME = 20  # 每次执行后的等待秒数

# ===========================================

def run_task():
    # 检查场景文件是否存在
    if not os.path.exists(SC_PATH):
        print(f"错误: 找不到场景文件 {SC_PATH}")
        return

    for i in range(1, COUNT + 1):
        print(f"--- 正在处理第 {i}/{COUNT} 张图片 ---")

        # 构建命令
        # [i] 是索引，[SC_PATH] 是场景路径
        command = [
            "python", "get_one_img.py",
            "-i", str(i),
            "-sc", SC_PATH
        ]

        try:
            # 执行命令并等待完成
            subprocess.run(command, check=True)
            print(f"第 {i} 张处理完成，等待 {SLEEP_TIME} 秒...")
        except subprocess.CalledProcessError as e:
            print(f"执行出错: {e}")

        # 停顿，给 GTA5 渲染和保存的时间
        time.sleep(SLEEP_TIME)

    print("所有任务已完成！")

if __name__ == "__main__":
    run_task()