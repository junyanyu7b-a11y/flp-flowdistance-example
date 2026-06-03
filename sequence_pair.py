# ================================
# sequence_pair.py
# Sequence-Pair 解码函数
# ================================


def decode_sequence_pair(seq1, seq2, sizes):
    """
    根据 sequence-pair 生成一个不重叠的矩形布局

    seq1, seq2:
        两个区域排列

    sizes:
        每个区域的尺寸
        例如：
        {
            "receiving": (4, 3),
            "storage": (5, 4)
        }

    返回：
        layout:
        {
            "receiving": (x, y, width, height),
            ...
        }
    """

    # 1. 记录每个区域在 seq1 和 seq2 中的位置
    pos1 = {area: index for index, area in enumerate(seq1)}
    pos2 = {area: index for index, area in enumerate(seq2)}

    # 2. 初始化每个区域的 x, y 坐标
    x_coords = {area: 0 for area in seq1}
    y_coords = {area: 0 for area in seq1}

    # 3. 保存左右关系和上下关系
    horizontal_edges = []  # A 在 B 左边
    vertical_edges = []    # A 在 B 下边

    # 4. 根据 sequence-pair 判断区域之间的相对位置
    for i in range(len(seq1)):
        for j in range(i + 1, len(seq1)):

            area_i = seq1[i]
            area_j = seq1[j]

            # 如果 area_i 在两个序列中都排在 area_j 前面
            # 则 area_i 在 area_j 左边
            if pos1[area_i] < pos1[area_j] and pos2[area_i] < pos2[area_j]:
                horizontal_edges.append((area_i, area_j))

            # 如果 area_i 在 seq1 中排前面，但在 seq2 中排后面
            # 则 area_j 在 area_i 下边
            elif pos1[area_i] < pos1[area_j] and pos2[area_i] > pos2[area_j]:
                vertical_edges.append((area_j, area_i))

    # 5. 根据左右关系计算 x 坐标
    # 如果 A 在 B 左边，则 x_B >= x_A + width_A
    for _ in range(len(seq1)):
        for left_area, right_area in horizontal_edges:

            left_x = x_coords[left_area]
            left_width = sizes[left_area][0]

            new_x = left_x + left_width

            if new_x > x_coords[right_area]:
                x_coords[right_area] = new_x

    # 6. 根据上下关系计算 y 坐标
    # 如果 A 在 B 下边，则 y_B >= y_A + height_A
    for _ in range(len(seq1)):
        for lower_area, upper_area in vertical_edges:

            lower_y = y_coords[lower_area]
            lower_height = sizes[lower_area][1]

            new_y = lower_y + lower_height

            if new_y > y_coords[upper_area]:
                y_coords[upper_area] = new_y

    # 7. 整理成 layout
    layout = {}

    for area in seq1:
        width, height = sizes[area]
        x = x_coords[area]
        y = y_coords[area]

        layout[area] = (x, y, width, height)

    return layout