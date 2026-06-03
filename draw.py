# ================================
# draw.py
# 画 layout 图和 fitness curve 图
# ================================

import matplotlib.pyplot as plt


def draw_layout(layout, output_path="best_layout.png"):
    """
    画 best layout 图
    """

    fig, ax = plt.subplots()

    for area, rect in layout.items():
        x, y, width, height = rect

        rectangle = plt.Rectangle(
            (x, y),
            width,
            height,
            fill=False
        )

        ax.add_patch(rectangle)

        center_x = x + width / 2
        center_y = y + height / 2

        ax.text(
            center_x,
            center_y,
            area,
            ha="center",
            va="center",
            fontsize=8
        )

    max_x = max(x + width for x, y, width, height in layout.values())
    max_y = max(y + height for x, y, width, height in layout.values())

    ax.set_xlim(0, max_x + 1)
    ax.set_ylim(0, max_y + 1)

    ax.set_aspect("equal")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_title("Best Layout")

    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()


def draw_fitness_curve(fitness_curve, output_path="fitness_curve.png"):
    """
    画 fitness curve 图
    """

    plt.figure()

    plt.plot(fitness_curve)

    plt.xlabel("Generation")
    plt.ylabel("Best Fitness")
    plt.title("Fitness Curve")

    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()