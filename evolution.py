import matplotlib.pyplot as plt
import numpy as np
from collections import defaultdict


def inverse_collatz(n, M):
    """
    Generate inverse Collatz paths up to M steps starting from n.
    Returns a dictionary: step -> list of possible numbers.
    """
    paths = defaultdict(list)
    paths[0] = [n]

    for step in range(1, M + 1):
        prev_nums = paths[step - 1]
        next_nums = set()
        for x in prev_nums:
            # Case 1: inverse of n -> n * 2
            next_nums.add(x * 2)
            # Case 2: inverse of (3n + 1) if integer and odd
            if (x - 1) % 3 == 0:
                next_nums.add((x - 1) // 3)
        paths[step] = sorted(next_nums)
    return paths


def plot_inverse_collatz_summary(n, M, use_log_scale=True):
    """
    Plot inverse Collatz paths and summary stats:
      - gray scatter for all values
      - red line = mean
      - blue dashed lines = 25th and 75th percentiles
      - light blue fill between 25–75%
    """
    paths = inverse_collatz(n, M)

    steps = sorted(paths.keys())
    means, q25, q75 = [], [], []

    for s in steps:
        values = np.array(paths[s])
        means.append(np.mean(values))
        q25.append(np.percentile(values, 25))
        q75.append(np.percentile(values, 75))

    # === Plot setup ===
    fig, ax1 = plt.subplots(figsize=(10, 6))

    # Scatter all values
    for s in steps:
        ax1.scatter([s] * len(paths[s]), paths[s], color='gray', alpha=0.4, s=10)

    ax1.set_xlabel("Inverse step")
    ax1.set_ylabel("Possible numbers")
    ax1.set_title(f"Inverse Collatz paths starting from n={n}")

    if use_log_scale:
        ax1.set_yscale("log")

    # === Secondary axis for summary stats ===
    ax2 = ax1.twinx()

    ax2.plot(steps, means, color='red', linewidth=2, label='Mean')
    ax2.plot(steps, q25, color='blue', linestyle='--', linewidth=1.5, label='25% Quantile')
    ax2.plot(steps, q75, color='blue', linestyle='--', linewidth=1.5, label='75% Quantile')
    ax2.fill_between(steps, q25, q75, color='blue', alpha=0.15, label='25–75% Range')

    ax2.set_ylabel("Mean / Quantile (log scale optional)", color='blue')
    ax2.tick_params(axis='y', labelcolor='blue')

    ax2.legend(loc='upper left')
    plt.tight_layout()
    plt.show()


# === Example usage ===
if __name__ == "__main__":
    n = 7  # starting number
    M = 100i  # number of inverse steps
    plot_inverse_collatz_summary(n, M)
