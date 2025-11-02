from tqdm import tqdm
import matplotlib.pyplot as plt


class CollatzTreeSlimNode:
    """Slim node that stores only integer values."""

    def __init__(self, value: int, level: int = 0):
        self.value = value  # always int
        self.level = level
        self.children = []

    def __repr__(self):
        return f"Node({self.value}, level={self.level})"


class CollatzTreeSlim:
    """Slim inverse Collatz tree storing only integers."""

    def __init__(self):
        self.root = CollatzTreeSlimNode(1)
        self.nodes_by_level = {0: [self.root]}
        self.all_integers = {1}  # track all integers generated

    def inverse_collatz_children(self, x: int):
        """Return integer children using inverse Collatz rules, discard fractions."""
        children = []

        # Rule 1: multiply by 2
        children.append(x * 2)

        # Rule 2: (x - 1) / 3 only if divisible by 3
        if (x - 1) % 3 == 0:
            y = (x - 1) // 3
            if y > 1:  # only integers > 1
                children.append(y)

        return children

    def roll_out(self, max_steps: int):
        """Roll out the tree only storing integers."""
        frontier = [self.root]

        for level in tqdm(range(1, max_steps + 1), desc="Rolling out tree"):
            next_frontier = []

            for node in frontier:
                for child_val in self.inverse_collatz_children(node.value):
                    if child_val not in self.all_integers:
                        child = CollatzTreeSlimNode(child_val, level=level)
                        node.children.append(child)
                        next_frontier.append(child)
                        self.all_integers.add(child_val)

            if not next_frontier:
                break  # nothing more to roll out

            self.nodes_by_level[level] = next_frontier
            frontier = next_frontier

    def plot_full_coverage_per_level(self, max_level=None):
        """
        For each tree level, determine the largest integer `n` such that
        all integers 1..n are present in the tree up to that level.
        Plots n vs level.
        """
        if max_level is None:
            max_level = max(self.nodes_by_level.keys())

        # Track all integers cumulatively per level
        cumulative_integers = set()
        levels = []
        max_n_per_level = []

        for level in range(max_level + 1):
            nodes = self.nodes_by_level.get(level, [])
            for node in nodes:
                cumulative_integers.add(node.value)

            # Find the largest n such that 1..n are all in cumulative_integers
            n = 0
            while n + 1 in cumulative_integers:
                n += 1

            levels.append(level)
            max_n_per_level.append(n)

        # Plot
        plt.figure(figsize=(10, 5))
        plt.plot(levels, max_n_per_level, marker="o", color="blue")
        plt.xlabel("Tree level")
        plt.ylabel("Max n with full coverage 1..n")
        plt.title("Max integers fully covered up to each level")
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.show()


if __name__ == "__main__":
    collatz_tree = CollatzTreeSlim()
    collatz_tree.roll_out(max_steps=60)
    collatz_tree.plot_full_coverage_per_level()


