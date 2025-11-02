# 🧬 Genetic Algorithm Knapsack Solver

## 📘 Overview

This project demonstrates solving the **Knapsack Problem** using a **Genetic Algorithm (GA)**.
Instead of using Google’s proprietary solver library, this implementation adapts **Google’s dataset** into a GA structure — evolving potential solutions over generations to find a near-optimal combination of items.

---

## 🧠 What Is the Knapsack Problem?

The knapsack problem asks:

> “Given a set of items, each with a value and a weight, how can we maximize the total value without exceeding a weight limit?”

The GA treats each possible selection of items as a **chromosome**, where:

* `1` = item selected
* `0` = item not selected

Each chromosome’s **fitness** is the total value if it fits the weight capacity — or `-1` if it’s overweight.

---

## ⚙️ Features

* ✅ Implements **Genetic Algorithm principles** (selection, crossover, mutation).
* ✅ Automatically **fixes data mismatches** from Google’s dataset.
* ✅ Supports **multiple constraints** (multi-dimensional knapsack).
* ✅ Includes **early stopping** when no improvement occurs.
* ✅ Displays **generation progress** and the **final optimal result**.

---

## 🧩 Algorithm Steps

1. **Initialize** a random population of chromosomes.
2. **Evaluate fitness** for each (total value if within capacity).
3. **Select parents** from top performers.
4. **Apply crossover** to create new offspring.
5. **Mutate** random genes for diversity.
6. **Repeat** until max generations or stagnation.

---

## 📊 Sample Output

```
Gen  1 | best value=6089 | weights=[241] / caps=[850]
...
Stopping early after 83 generations (no improvement for 40).

=== FINAL SOLUTION ===
Best total value: 7775
Weights per constraint: [351]
Capacities: [850]
Chosen items (0/1): [1, 1, 1, 1, ...]
```

This output means the algorithm found a combination worth **7775** within the **850** weight capacity.

---

## 📚 References

* Concepts learned from **Algorithm coursework** and **Genetic Algorithm theory**.
* Data adapted from Google’s **Knapsack optimization example**.
* Additional help from open-source GA research and academic tutorials.
