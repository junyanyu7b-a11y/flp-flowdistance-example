# ================================
# ga.py
# 简单遗传算法 GA
# ================================

import random
from fitness import evaluate_sequence_pair


def create_random_sequence_pair(areas):
    """
    随机生成一个 sequence-pair
    """

    seq1 = areas.copy()
    seq2 = areas.copy()

    random.shuffle(seq1)
    random.shuffle(seq2)

    return seq1, seq2


def tournament_selection(population, tournament_size=3):
    """
    锦标赛选择：
    随机选几个个体，返回其中 fitness 最小的个体
    """

    candidates = random.sample(population, tournament_size)

    best = min(candidates, key=lambda individual: individual["fitness"])

    return best


def order_crossover(parent1, parent2):
    """
    顺序交叉：
    保留 parent1 的一段，
    其余位置按 parent2 的顺序补齐。
    """

    n = len(parent1)

    start = random.randint(0, n - 2)
    end = random.randint(start + 1, n - 1)

    child = [None] * n

    # 保留 parent1 的一段
    child[start:end + 1] = parent1[start:end + 1]

    # parent2 中还没有出现在 child 里的区域
    remaining = [area for area in parent2 if area not in child]

    # 按顺序填入空位
    index = 0
    for i in range(n):
        if child[i] is None:
            child[i] = remaining[index]
            index += 1

    return child


def mutate_sequence(sequence):
    """
    变异：
    随机交换排列中的两个区域
    """

    new_sequence = sequence.copy()

    i, j = random.sample(range(len(new_sequence)), 2)

    new_sequence[i], new_sequence[j] = new_sequence[j], new_sequence[i]

    return new_sequence


def run_simple_ga(
    areas,
    sizes,
    flow_matrix,
    lambda_area,
    population_size=20,
    generations=50,
    crossover_rate=0.8,
    mutation_rate=0.2
):
    """
    用简单 GA 搜索 best sequence-pair
    """

    # 1. 初始化种群
    population = []

    for _ in range(population_size):

        seq1, seq2 = create_random_sequence_pair(areas)

        fitness, layout, flow_distance, layout_area = evaluate_sequence_pair(
            seq1,
            seq2,
            sizes,
            flow_matrix,
            lambda_area
        )

        individual = {
            "seq1": seq1,
            "seq2": seq2,
            "fitness": fitness,
            "layout": layout,
            "flow_distance": flow_distance,
            "layout_area": layout_area
        }

        population.append(individual)

    # 2. 记录每一代最好的 fitness
    fitness_curve = []

    # 3. 开始迭代
    for generation in range(generations):

        new_population = []

        # 精英保留：保留当前最好的一个个体
        best_individual = min(population, key=lambda individual: individual["fitness"])
        new_population.append(best_individual)

        # 生成剩余个体
        while len(new_population) < population_size:

            # 选择父代
            parent_a = tournament_selection(population)
            parent_b = tournament_selection(population)

            # 交叉
            if random.random() < crossover_rate:
                child_seq1 = order_crossover(parent_a["seq1"], parent_b["seq1"])
                child_seq2 = order_crossover(parent_a["seq2"], parent_b["seq2"])
            else:
                child_seq1 = parent_a["seq1"].copy()
                child_seq2 = parent_a["seq2"].copy()

            # 变异
            if random.random() < mutation_rate:
                child_seq1 = mutate_sequence(child_seq1)

            if random.random() < mutation_rate:
                child_seq2 = mutate_sequence(child_seq2)

            # 评价子代
            fitness, layout, flow_distance, layout_area = evaluate_sequence_pair(
                child_seq1,
                child_seq2,
                sizes,
                flow_matrix,
                lambda_area
            )

            child = {
                "seq1": child_seq1,
                "seq2": child_seq2,
                "fitness": fitness,
                "layout": layout,
                "flow_distance": flow_distance,
                "layout_area": layout_area
            }

            new_population.append(child)

        # 更新种群
        population = new_population

        # 记录当前最优
        best_individual = min(population, key=lambda individual: individual["fitness"])
        fitness_curve.append(best_individual["fitness"])

        # 每 10 代打印一次
        if generation % 10 == 0:
            print(f"Generation {generation}: Best Fitness = {best_individual['fitness']}")

    best_individual = min(population, key=lambda individual: individual["fitness"])

    return best_individual, fitness_curve