# ================================
# geometry.py
# 几何计算函数
# ================================


def get_center(rect):
    """
    计算矩形中心点

    rect:
        (x, y, width, height)

    返回：
        (center_x, center_y)
    """

    x, y, width, height = rect

    center_x = x + width / 2
    center_y = y + height / 2

    return center_x, center_y


def manhattan_distance(center1, center2):
    """
    计算两个点之间的曼哈顿距离

    曼哈顿距离 =
        横向距离 + 纵向距离
    """

    x1, y1 = center1
    x2, y2 = center2

    distance = abs(x1 - x2) + abs(y1 - y2)

    return distance


def calculate_layout_area(layout):
    """
    计算整个 layout 的占用面积

    layout:
        {
            "receiving": (x, y, width, height),
            ...
        }

    返回：
        layout_width × layout_height
    """

    max_x = 0
    max_y = 0

    for rect in layout.values():
        x, y, width, height = rect

        right = x + width
        top = y + height

        max_x = max(max_x, right)
        max_y = max(max_y, top)

    layout_area = max_x * max_y

    return layout_area