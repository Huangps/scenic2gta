import json
import cv2
import numpy as np


def visualize_kitti_style(json_path, image_path):
    # 1. 加载数据
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    img = cv2.imread(image_path)
    if img is None:
        return
    img_h, img_w = img.shape[:2]

    edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),  # 底面
        (4, 5), (5, 6), (6, 7), (7, 4),  # 顶面
        (0, 6), (1, 7), (2, 4), (3, 5)  # 侧边连接
    ]

    # 根据你之前的调试结果，如果有固定位移请设置，归一化后通常为 0
    offset_x = 0
    offset_y = 0

    for veh in data['vehicles']:
        if not veh or 'corners2D' not in veh:
            continue

        corners = veh['corners2D']

        # 2. 坐标钳位与映射
        # KITTI 处理方式：将超出 [0, 1] 范围的坐标限制在边缘，防止 Bbox 溢出
        pts = []
        for p in corners:
            # 钳位逻辑：max(0, min(1, val))
            clamped_x = max(0.0, min(1.0, p['x']))
            clamped_y = max(0.0, min(1.0, p['y']))

            px = int(clamped_x * img_w) - offset_x
            py = int(clamped_y * img_h) - offset_y
            pts.append((px, py))

        # 3. 3D 连线逻辑（解决拉扯）
        # 只有当一条线的两个端点都在屏幕内（visible 为 true）时才绘制
        for start, end in edges:
            if corners[start]['visible'] and corners[end]['visible']:
                cv2.line(img, pts[start], pts[end], (0, 255, 0), 2)

        # 4. 计算 2D 边界框 (AABB)
        # KITTI 规范：基于可见顶点的最小外接矩形，并限制在图像内
        visible_xs = [pts[i][0] for i in range(8) if corners[i]['visible']]
        visible_ys = [pts[i][1] for i in range(8) if corners[i]['visible']]

        if visible_xs and visible_ys:
            x_min, y_min = min(visible_xs), min(visible_ys)
            x_max, y_max = max(visible_xs), max(visible_ys)

            # 画红色 2D 框
            cv2.rectangle(img, (x_min, y_min), (x_max, y_max), (0, 0, 255), 1)

    cv2.imshow("KITTI Style Visualization", img)
    cv2.imwrite("kitti_aligned_result.jpg", img)
    cv2.waitKey(0)


if __name__ == "__main__":
    visualize_kitti_style("output_data/scene_0.json", "output_data/scene_0.jpg")