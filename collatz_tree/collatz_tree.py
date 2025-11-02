from fractions import Fraction
import matplotlib.pyplot as plt
import numpy as np


class CollatzNode:
    """Node in the inverse Collatz tree."""

    def __init__(self, value, level=0, was_fraction=False):
        self.value = value  # can be int or Fraction
        self.level = level
        self.children = []
        self.is_integer = (
            value.denominator == 1
            if isinstance(value, Fraction)
            else isinstance(value, int)
        )

        self.was_fraction = was_fraction  # True if this node started as proper fraction

    def __repr__(self):
        val = (
            int(self.value)
            if self.is_integer
            else f"{self.value.numerator}/{self.value.denominator}"
        )
        return f"Node({val}, level={self.level}, int={self.is_integer}, was_fraction={self.was_fraction})"


class InverseCollatzTree:
    """Inverse Collatz tree with integer tracking and visualization."""

    def __init__(self):
        self.root = CollatzNode(Fraction(1))
        self.nodes_by_level = {0: [self.root]}
        self.all_nodes = [self.root]
        self.integer_values = {1}

    def inverse_collatz_children(self, x):
        """Generate children from x using inverse Collatz operations."""
        children = []
        # 1. Multiply by 2
        children.append(Fraction(x * 2))

        # 2. (x - 1) / 3 (may yield Fraction)
        candidate = Fraction(x - 1, 3)
        if candidate > 0:  # strictly greater than 1 to avoid loops or invalids
            children.append(candidate)

        return children

    def roll_out(self, max_steps: int):
        """Expand the tree up to a given depth."""
        frontier = [self.root]

        for step in range(1, max_steps + 1):
            next_frontier = []

            for node in frontier:
                for child_val in self.inverse_collatz_children(node.value):
                    # Determine if this node started as proper fraction
                    was_fraction = not node.is_integer

                    child = CollatzNode(child_val, level=step)

                    node.children.append(child)
                    next_frontier.append(child)
                    self.all_nodes.append(child)

                    # Check if a proper fraction became integer
                    if child.is_integer and child.was_fraction:
                        raise RuntimeError(
                            f"Fraction {node.value} became integer {child.value} at level {step}"
                        )

                    # Check if integer already exists
                    if child.is_integer:
                        int_val = int(child.value)

                        # if int_val in self.integer_values:
                        #    msg = f"Duplicate integer {int_val} generated at level {step} (from parent {node.value})"
                        #    raise RuntimeError(msg)

                        self.integer_values.add(int_val)

            self.nodes_by_level[step] = next_frontier
            frontier = next_frontier

    def plot_collatz_distribution(self):
        """Plot integer statistics across tree levels in 4-row subplot."""
        max_level = max(self.nodes_by_level.keys())

        integers_per_level = []
        fraction_per_level = []

        for level in range(max_level + 1):
            nodes = self.nodes_by_level[level]
            num_nodes = len(nodes)
            num_integers = sum(1 for n in nodes if n.is_integer)

            integers_per_level.append(num_integers)
            fraction_per_level.append(num_integers / num_nodes if num_nodes > 0 else 0)

        # Cumulative sum of integers per level
        cumulative_integers_count = np.cumsum(integers_per_level)

        # Total nodes up to each level in a binary tree: sum of 2^0 + 2^1 + ... + 2^level
        total_nodes_up_to_level = np.array([2 ** (l + 1) - 1 for l in range(max_level + 1)])
        cumulative_fraction = cumulative_integers_count / total_nodes_up_to_level

        # --------------------------
        # Plotting
        # --------------------------
        fig, axs = plt.subplots(4, 1, figsize=(12, 12), sharex=True)

        # 1. Absolute integers per level
        axs[0].plot(range(max_level + 1), integers_per_level, marker="o", color="red")
        axs[0].set_ylabel("Abs integers")
        axs[0].set_title("Absolute number of integers per level")
        axs[0].grid(True, linestyle="--", alpha=0.5)

        # 2. Fraction per level
        axs[1].plot(range(max_level + 1), fraction_per_level, marker="o", color="blue")
        axs[1].set_ylabel("Fraction")
        axs[1].set_title("Fraction of integers per level")
        axs[1].grid(True, linestyle="--", alpha=0.5)

        # 3. Cumulative absolute integers
        axs[2].plot(
            range(max_level + 1), cumulative_integers_count, marker="o", color="green"
        )
        axs[2].set_ylabel("Cumulative abs")
        axs[2].set_title("Cumulative number of integers up to each level")
        axs[2].grid(True, linestyle="--", alpha=0.5)

        # 4. Cumulative fraction
        axs[3].plot(
            range(max_level + 1), cumulative_fraction, marker="o", color="purple"
        )
        axs[3].set_xlabel("Level")
        axs[3].set_ylabel("Cumulative fraction")
        axs[3].set_title("Cumulative fraction of integers up to each level")
        axs[3].grid(True, linestyle="--", alpha=0.5)

        plt.tight_layout()
        plt.show()


# -------------------------------------------------------------------------
# Example usage
# -------------------------------------------------------------------------
if __name__ == "__main__":
    collatz_tree = InverseCollatzTree()
    collatz_tree.roll_out(max_steps=22)
    collatz_tree.plot_collatz_distribution()
