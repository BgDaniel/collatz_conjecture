import json
from typing import Dict
from constants import CACHE_FILE

class CollatzCache:
    """Singleton cache for Collatz sequences."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(CollatzCache, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return  # already initialized
        self.cache: Dict[str, Dict] = {}
        self._load()
        self._initialized = True

    def _load(self) -> None:
        """Load cache from JSON file if it exists."""
        if CACHE_FILE.exists():
            with open(CACHE_FILE, "r") as f:
                data = json.load(f)
                self.cache.clear()
                self.cache.update(data)

    def save(self) -> None:
        """Save current cache to JSON file."""
        with open(CACHE_FILE, "w") as f:
            json.dump(self.cache, f, indent=4)

    def get(self, n: int) -> Dict:
        return self.cache.get(str(n))

    def set(self, n: int, sequence: list, n_steps: int, binary_steps: str) -> None:
        self.cache[str(n)] = {
            "sequence": sequence,
            "n_steps": n_steps,
            "binary_steps": binary_steps
        }
        self.save()
