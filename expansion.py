from collections import deque
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
from tqdm import tqdm


def minimal_collatz_levels(M: int, plot: bool = False):
    """
    Compute minimal tree levels m(n) for each n=1..M.
    """
    if M < 1:
        return []

    # Initialize frontier and integer set
    all_integers = {1}
    frontier = deque([1])
    current_level = 0
    levels_dict = {}

    def inverse_collatz_children(x: int):
        children = [x * 2]
        if (x - 1) % 3 == 0:
            y = (x - 1) // 3
            children.append(y)
        return children

    pbar = tqdm(total=M, desc=f"Level {current_level}")

    # Expand until all n=1..M are covered
    while max(levels_dict.keys(), default=0) < M:
        current_level += 1

        pbar.set_description(f"Expanding level {current_level}")

        next_frontier = deque()

        while frontier:
            x = frontier.popleft()
            for child in inverse_collatz_children(x):
                if child not in all_integers:
                    all_integers.add(child)
                    next_frontier.append(child)

        frontier = next_frontier

        # Update minimal levels for all n ≤ M
        updated_count = 0
        for n in range(1, M + 1):
            if n not in levels_dict and all(k in all_integers for k in range(1, n + 1)):
                levels_dict[n] = current_level
                updated_count += 1

        pbar.update(updated_count)

        if not frontier:
            break

    pbar.close()

    results = [(n, levels_dict[n]) for n in range(1, M + 1)]

    # ------------------------
    # Plot
    # ------------------------
    if plot:
        ns = np.array([n for n, _ in results])
        levels = np.array([lvl for _, lvl in results])

        # Log fit
        def log_model(x, a, b):
            return a * np.log(x) + b

        popt, _ = curve_fit(log_model, ns, levels, p0=[1, 1])
        levels_fit = log_model(ns, *popt)
        residuals = levels - levels_fit
        ss_res = np.sum(residuals**2)
        ss_tot = np.sum((levels - np.mean(levels))**2)
        r2 = 1 - ss_res / ss_tot

        plt.figure(figsize=(10, 5))
        plt.plot(ns, levels, linestyle="-", color="blue", label="Actuals")
        plt.plot(ns, levels_fit, linestyle="-", color="red", label=f"Log fit")
        plt.xlabel("Integer n")
        plt.ylabel("Minimal tree level m(n)")
        plt.title(f"Minimal inverse Collatz tree level to cover 1..n (n ≤ {M})")
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.legend()
        plt.text(0.5 * M, min(levels), f"R² = {r2:.4f}", color="red", fontsize=10)
        plt.show()

    return results


if __name__ == "__main__":
    minimal_collatz_levels(M=2500, plot=True)
