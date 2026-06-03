# FLP FlowDistance Example

This is a small experiment for the Facility Layout Problem.

## Purpose

The purpose of this project is to learn how to use:

- Sequence-Pair representation
- Genetic Algorithm
- Flow Matrix
- FlowDistance evaluation function

for a simple warehouse area layout problem.

## Problem Setting

The warehouse has five areas:

- receiving
- storage
- picking
- packing
- shipping

The flow matrix represents the movement frequency between areas.

Example:

```text
receiving -> storage = 8
storage -> picking = 10
picking -> packing = 12
packing -> shipping = 15
```

## Evaluation Function

The evaluation function is:

```text
Fitness = FlowDistance + λ × LayoutArea
```

where:

```text
FlowDistance = Σ flow(i, j) × distance(i, j)
```

The distance is calculated by Manhattan distance between the center points of two areas.

```text
distance(i, j)
= |center_x_i - center_x_j| + |center_y_i - center_y_j|
```

The smaller the Fitness, the better the layout.

## Project Structure

```text
flp-flowdistance-example/
│
├── data.py              # Define areas, sizes, and flow matrix
├── geometry.py          # Calculate center points, Manhattan distance, and layout area
├── sequence_pair.py     # Decode sequence-pair into a non-overlapping layout
├── fitness.py           # Calculate FlowDistance and Fitness
├── ga.py                # Run a simple genetic algorithm
├── draw.py              # Draw layout and fitness curve
├── main.py              # Main execution file
│
├── best_layout.png      # Best layout image
├── fitness_curve.png    # Fitness curve image
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

Install required package:

```bash
pip install -r requirements.txt
```

Run the experiment:

```bash
python main.py
```

## Output

The program outputs:

- best sequence-pair
- best layout
- FlowDistance
- LayoutArea
- Fitness
- fitness curve

It also saves:

- `best_layout.png`
- `fitness_curve.png`

## Result Example

In this experiment, the GA searched a better layout.

Example result:

```text
FlowDistance = 176.5
LayoutArea = 84
Fitness = 184.9
```

Compared with the manual layout:

```text
FlowDistance = 184.5
LayoutArea = 80
Fitness = 192.5
```

Although the layout area became slightly larger, the FlowDistance became smaller.  
Therefore, the total Fitness improved.

This means that the FlowDistance evaluation function encourages areas with high movement frequency to be placed closer.

## Figures

### Best Layout

![Best Layout](best_layout.png)

### Fitness Curve

![Fitness Curve](fitness_curve.png)

## Learning Point

The main learning point of this project is the evaluation function.

Instead of only minimizing layout area, this project evaluates the layout by considering both movement frequency and distance.

```text
Fitness = FlowDistance + λ × LayoutArea
```

This is useful for warehouse area layout problems because high-frequency movement areas should be placed closer to reduce total material handling distance.