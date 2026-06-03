# ================================
# fitness.py
# 计算 FlowDistance 和 Fitness
# ================================

from geometry import get_center, manhattan_distance, calculate_layout_area
from sequence_pair import decode_sequence_pair


def calculate_flow_distance(layout, flow_matrix):
    """
    计算 FlowDistance

    FlowDistance = Σ flow(i, j) × distance(i, j)

    layout:
        {
            "receiving": (x, y, width, height),
            ...
        }

    flow_matrix:
        {
            ("receiving", "storage"): 8,
            ...
        }
    """

    total_flow_distance = 0

    # 遍历 flow matrix 中的每一条移动关系
    for (area_i, area_j), flow in flow_matrix.items():

        # 计算区域 i 和区域 j 的中心点
        center_i = get_center(layout[area_i])
        center_j = get_center(layout[area_j])

        # 计算两个中心点之间的曼哈顿距离
        distance = manhattan_distance(center_i, center_j)

        # 计算 flow × distance
        cost = flow * distance

        # 累加
        total_flow_distance += cost

    return total_flow_distance


def evaluate_sequence_pair(seq1, seq2, sizes, flow_matrix, lambda_area):
    """
    评价一个 sequence-pair 的好坏

    步骤：
        1. sequence-pair 解码成 layout
        2. 计算 FlowDistance
        3. 计算 LayoutArea
        4. 计算 Fitness

    Fitness 越小，layout 越好
    """

    # 1. sequence-pair 解码成 layout
    layout = decode_sequence_pair(seq1, seq2, sizes)

    # 2. 计算 FlowDistance
    flow_distance = calculate_flow_distance(layout, flow_matrix)

    # 3. 计算 LayoutArea
    layout_area = calculate_layout_area(layout)

    # 4. 计算 Fitness
    fitness = flow_distance + lambda_area * layout_area

    return fitness, layout, flow_distance, layout_area