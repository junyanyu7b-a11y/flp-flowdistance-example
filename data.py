# ================================
# data.py
# 定义实验数据
# ================================

# 仓库区域列表
areas = [
    "receiving",  # 收货区
    "storage",   # 存储区
    "picking",   # 拣选区
    "packing",   # 包装区
    "shipping"   # 出货区
]


# 每个区域的矩形尺寸
# 格式：区域名: (宽度, 高度)
sizes = {
    "receiving": (4, 3),
    "storage":   (5, 4),
    "picking":   (4, 3),
    "packing":   (3, 3),
    "shipping":  (4, 3)
}


# flow matrix
# 表示两个区域之间的移动频度
flow_matrix = {
    ("receiving", "storage"): 8,
    ("storage", "picking"): 10,
    ("picking", "packing"): 12,
    ("packing", "shipping"): 15
}


# layout area penalty 的权重
lambda_area = 0.1