import os
from pathlib import Path

# Get cache file path from environment variable, fallback to default
CACHE_FILE = Path(os.getenv("COLLATZ_CACHE_FILE", "collatz_cache.json"))


# Keys used in cache dictionaries
KEY_SEQUENCE = "sequence"
KEY_N_STEPS = "n_steps"
KEY_BINARY_STEPS = "binary_steps"