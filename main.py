# ================================
# main.py
# 主运行文件
# ================================

from data import areas, sizes, flow_matrix, lambda_area
from ga import run_simple_ga
from draw import draw_layout, draw_fitness_curve


def main():
    print("Facility Layout Problem Example")
    print("===============================")

    print("\nAreas:")
    print(areas)

    print("\nFlow Matrix:")
    print(flow_matrix)

    # 运行 GA
    best_individual, fitness_curve = run_simple_ga(
        areas=areas,
        sizes=sizes,
        flow_matrix=flow_matrix,
        lambda_area=lambda_area,
        population_size=20,
        generations=50,
        crossover_rate=0.8,
        mutation_rate=0.2
    )

    print("\nBest GA Result:")
    print("Best seq1 =", best_individual["seq1"])
    print("Best seq2 =", best_individual["seq2"])
    print("Best layout =", best_individual["layout"])
    print("FlowDistance =", best_individual["flow_distance"])
    print("LayoutArea =", best_individual["layout_area"])
    print("Fitness =", best_individual["fitness"])

    print("\nFitness Curve:")
    print(fitness_curve)

    # 画图
    draw_layout(best_individual["layout"], "best_layout.png")
    draw_fitness_curve(fitness_curve, "fitness_curve.png")

    print("\nSaved figures:")
    print("best_layout.png")
    print("fitness_curve.png")


if __name__ == "__main__":
    main()