import random
from typing import List, Tuple

# --------------------------
# Paste Google's DATA here:
# --------------------------
GOOGLE_DATA = {
    # NOTE: Replace these with the arrays you copied from Google's page.
    # The fixer below will align lengths automatically if they don't match.
    "values": [360, 83, 59, 130, 431, 67, 230, 52, 93, 125, 670, 892, 600,
               38,  48, 147,  78, 256,  63,  17, 120, 164, 432,  35,  92,
               110,  22,  42,  50, 323, 514,  28,  87,  73,  78,  15,  26,
                78, 210,  36,  85, 189, 274,  43,  33,  10,  19,  10,  89,  49, 142],
    "weights": [[7, 0, 30, 22, 80, 94, 11,  0, 36,  0,  3,  6,  0,
                 0,  0,  0,  0,  0,  0, 36,  0,  0,  0, 26,  0,  0,  0,
                 0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,  0,
                 0,  0,  0,  0,  0,  0,  0,  0,  0]],
    "capacities": [850]
}

# --------------------------
# Hyperparameters (tweak me)
# --------------------------
POP_SIZE         = 100
ELITE_FRACTION   = 0.30
MUTATION_RATE    = 0.04
MAX_GENERATIONS  = 300
NO_IMPROVE_LIMIT = 40

# --------------------------
# Data normalization helpers
# --------------------------
def normalize_google_data(values: List[int], weights: List[List[int]], capacities: List[int]):
    """
    Make the arrays consistent:
    - Trims all item lists (values & each weight list) to the MIN common length.
    - Trims number of capacities to match number of weight-constraint lists.
    - Prints what it changed so you can verify.
    """
    # Constraint alignment
    if len(capacities) != len(weights):
        before_w, before_c = len(weights), len(capacities)
        m = min(before_w, before_c)
        weights = weights[:m]
        capacities = capacities[:m]
        print(f"[fix] constraints: weights lists = {before_w} -> {len(weights)}, "
              f"capacities = {before_c} -> {len(capacities)}")

    # Item-length alignment
    lengths = [len(values)] + [len(w) for w in weights]
    min_len = min(lengths)
    if len(set(lengths)) != 1:
        print(f"[fix] item lengths: values={len(values)}; per-weight={lengths[1:]}; "
              f"trimming all to {min_len}")
        values = values[:min_len]
        weights = [w[:min_len] for w in weights]

    return values, weights, capacities

# --------------------------
# GA utilities
# --------------------------
def random_chromosome(n_items: int) -> List[int]:
    return [random.randint(0, 1) for _ in range(n_items)]

def compute_weight_sums(chrom: List[int], weights: List[List[int]]) -> List[int]:
    out = []
    for wlist in weights:
        s = 0
        for take, w in zip(chrom, wlist):
            if take:
                s += w
        out.append(s)
    return out

def compute_value_sum(chrom: List[int], values: List[int]) -> int:
    total = 0
    for take, v in zip(chrom, values):
        if take:
            total += v
    return total

def is_feasible(sums: List[int], caps: List[int]) -> bool:
    return all(s <= c for s, c in zip(sums, caps))

def fitness(chrom: List[int], values: List[int], weights: List[List[int]], caps: List[int]) -> int:
    w_sums = compute_weight_sums(chrom, weights)
    if not is_feasible(w_sums, caps):
        return -1
    return compute_value_sum(chrom, values)

def select_parents(pop: List[List[int]], fit: List[int]) -> Tuple[List[int], List[int]]:
    ranked = sorted(zip(pop, fit), key=lambda t: t[1], reverse=True)
    cutoff = max(2, int(len(ranked) * ELITE_FRACTION))
    parent_pool = [p for p, _ in ranked[:cutoff]]
    return random.choice(parent_pool), random.choice(parent_pool)

def crossover(p1: List[int], p2: List[int]) -> List[int]:
    n = len(p1)
    if n <= 1:
        return p1[:]
    cut = random.randint(1, n - 1)
    return p1[:cut] + p2[cut:]

def mutate(chrom: List[int], rate: float) -> None:
    for i in range(len(chrom)):
        if random.random() < rate:
            chrom[i] = 1 - chrom[i]

def next_generation(pop: List[List[int]], values, weights, caps) -> List[List[int]]:
    fits = [fitness(c, values, weights, caps) for c in pop]
    ranked = sorted(zip(pop, fits), key=lambda t: t[1], reverse=True)
    sorted_pop = [p for p, _ in ranked]

    keep = max(2, int(ELITE_FRACTION * len(pop)))
    new_pop = [c[:] for c in sorted_pop[:keep]]

    while len(new_pop) < len(pop):
        p1, p2 = select_parents(sorted_pop, [fitness(c, values, weights, caps) for c in sorted_pop])
        child = crossover(p1, p2)
        mutate(child, MUTATION_RATE)
        new_pop.append(child)

    return new_pop

def run_ga(values: List[int], weights: List[List[int]], capacities: List[int]):
    n = len(values)
    pop = [random_chromosome(n) for _ in range(POP_SIZE)]

    best_fit = None
    best_sol = None
    no_improve = 0

    for gen in range(1, MAX_GENERATIONS + 1):
        fits = [fitness(c, values, weights, capacities) for c in pop]
        gen_best = max(fits)
        gen_idx = fits.index(gen_best)
        gen_sol = pop[gen_idx]

        if (best_fit is None) or (gen_best > best_fit):
            best_fit = gen_best
            best_sol = gen_sol[:]
            no_improve = 0
        else:
            no_improve += 1

        if gen % 20 == 0 or no_improve == 0:
            w_sums = compute_weight_sums(best_sol, weights)
            print(f"Gen {gen:3d} | best value={best_fit} | weights={w_sums} / caps={capacities}")

        if no_improve >= NO_IMPROVE_LIMIT:
            print(f"Stopping early after {gen} generations (no improvement for {NO_IMPROVE_LIMIT}).")
            break

        pop = next_generation(pop, values, weights, capacities)

    final_w_sums = compute_weight_sums(best_sol, weights)
    print("\n=== FINAL SOLUTION ===")
    print("Best total value:", best_fit)
    print("Weights per constraint:", final_w_sums)
    print("Capacities:", capacities)
    print("Chosen items (0/1):", best_sol)

def main():
    # Show original shapes (helps debugging)
    print("[info] original lengths:")
    print(f"  values:    {len(GOOGLE_DATA['values'])}")
    print(f"  weights:   {[len(w) for w in GOOGLE_DATA['weights']]} (per constraint)")
    print(f"  capacities:{len(GOOGLE_DATA['capacities'])}")

    # Normalize
    values, weights, capacities = normalize_google_data(
        GOOGLE_DATA["values"],
        GOOGLE_DATA["weights"],
        GOOGLE_DATA["capacities"]
    )

    print("[info] normalized lengths:")
    print(f"  values:    {len(values)}")
    print(f"  weights:   {[len(w) for w in weights]} (per constraint)")
    print(f"  capacities:{len(capacities)}")

    run_ga(values, weights, capacities)

if __name__ == "__main__":
    main()
