import cv2
import os

def verify_yolo_labels(image_path, label_path):
    # 读取图片获取实际尺寸
    img = cv2.imread(image_path)
    if img is None: return
    h, w = img.shape[:2]

    # 读取 YOLO 格式的 .txt 文件
    with open(label_path, 'r') as f:
        lines = f.readlines()

    for line in lines:
        parts = line.split()
        class_id = parts[0]
        # YOLO 格式: x_center, y_center, width, height (均为归一化值)
        x_c, y_c, bw, bh = map(float, parts[1:])

        # 还原为像素坐标
        # x_min = (x_center - width / 2) * img_width
        # y_min = (y_center - height / 2) * img_height
        x1 = int((x_c - bw / 2) * w)
        y1 = int((y_c - bh / 2) * h)
        x2 = int((x_c + bw / 2) * w)
        y2 = int((y_c + bh / 2) * h)

        # 绘制蓝色矩形框进行回检
        cv2.rectangle(img, (x1, y1), (x2, y2), (255, 0, 0), 2)
        cv2.putText(img, f"ID:{class_id}", (x1, y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

    cv2.imshow("Verify YOLO Labels", img)
    cv2.waitKey(0)

# 测试一张
verify_yolo_labels("output_data/scene_0.jpg", "labels/scene_0.txt")