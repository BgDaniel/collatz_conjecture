from typing import List, Tuple
from cache import CollatzCache
import constants as const


def compute_series(n: int, use_cache: bool = True) -> Tuple[List[int], int, str]:
    """
    Compute Collatz sequence for n and encode steps as a binary string.
    Uses a singleton cache which loads automatically from local file.
    """
    if n <= 0:
        raise ValueError("n must be a natural number (>=1).")

    cache = CollatzCache()

    # Check cache first
    cached = cache.get(n) if use_cache else None
    if cached:
        return cached[const.KEY_SEQUENCE], cached[const.KEY_N_STEPS], cached[const.KEY_BINARY_STEPS]

    # Compute sequence and binary steps
    sequence: List[int] = [n]
    binary_steps: List[str] = []
    current = n
    steps = 0

    while current != 1:
        if current % 2 == 0:
            current //= 2
            binary_steps.append("0")
        else:
            current = 3 * current + 1
            binary_steps.append("1")
        sequence.append(current)
        steps += 1

    # Save in cache
    if use_cache:
        cache.set(n, sequence, steps, "".join(binary_steps))

    return sequence, steps, "".join(binary_steps)


if __name__ == "__main__":
    numbers = [6, 7, 19, 27]

    for n in numbers:
        seq, steps, bin_steps = compute_series(n)
        print(f"n={n}, steps={steps}, binary={bin_steps}")
        print(f"Sequence: {seq}\n")
