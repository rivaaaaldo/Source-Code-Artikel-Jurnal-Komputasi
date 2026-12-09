
import random
from statistics import mean, pstdev

# ==========================================
# 1. GENERATE POLA AKSES MIXED
# Mengikuti fungsi pada kode asli aok.py
# ==========================================

def generate_mixed_references(n=2000, seed=42):
    random.seed(seed)
    refs = []

    for i in range(n):
        r = random.random()

        if r < 0.40:
            refs.append(random.randint(0, 15))

        elif r < 0.75:
            base = (i // 8) % 8 * 8
            refs.append(base + random.randint(0, 7))

        else:
            refs.append(random.randint(0, 127))

    return refs

# ==========================================
# 2. SIMULATOR CACHE DENGAN LFU
# ==========================================

class LFUSet:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.counter = 0
        self.hits = 0
        self.misses = 0

    def access(self, address):
        if address in self.cache:
            freq, order = self.cache[address]
            self.cache[address] = (freq + 1, order)
            self.hits += 1

        else:
            if len(self.cache) >= self.capacity:
                victim = min(
                    self.cache,
                    key=lambda x: (
                        self.cache[x][0],
                        self.cache[x][1]
                    )
                )
                del self.cache[victim]

            self.cache[address] = (1, self.counter)
            self.counter += 1
            self.misses += 1

# ==========================================
# 3. DIRECT MAPPING
# 32 SET, MASING-MASING 1 WAY
# ==========================================

def simulate_direct_mapping(refs):
    cache = [None] * 32
    hits = 0
    misses = 0

    for address in refs:
        index = address % 32

        if cache[index] == address:
            hits += 1
        else:
            cache[index] = address
            misses += 1

    return hits / len(refs) * 100

# ==========================================
# 4. 4-WAY SET ASSOCIATIVE
# 8 SET, MASING-MASING 4 WAY
# ==========================================

def simulate_four_way(refs):
    sets = [LFUSet(4) for _ in range(8)]

    for address in refs:
        index = address % 8
        sets[index].access(address)

    hits = sum(s.hits for s in sets)
    total = len(refs)

    return hits / total * 100

# ==========================================
# 5. FULLY ASSOCIATIVE
# 1 SET, 32 WAY
# ==========================================

def simulate_fully_associative(refs):
    cache = LFUSet(32)

    for address in refs:
        cache.access(address)

    return cache.hits / len(refs) * 100

# ==========================================
# 6. JALANKAN 100 PERCOBAAN
# ==========================================

def main():
    trials = 100
    accesses = 2000

    results = {
        "Direct Mapping": [],
        "4-Way Set Associative": [],
        "Fully Associative": []
    }

    for trial in range(trials):
        refs = generate_mixed_references(
            n=accesses,
            seed=trial
        )

        results["Direct Mapping"].append(
            simulate_direct_mapping(refs)
        )

        results["4-Way Set Associative"].append(
            simulate_four_way(refs)
        )

        results["Fully Associative"].append(
            simulate_fully_associative(refs)
        )

    print("=" * 65)
    print("HASIL SIMULASI CACHE MEMORY - TAHAP 2")
    print(f"Pola: Mixed | Akses: {accesses} | Percobaan: {trials}")
    print("=" * 65)

    for name, values in results.items():
        avg_hit = mean(values)
        avg_miss = 100 - avg_hit
        sd = pstdev(values)

        print(f"\n{name}")
        print(f"  Hit Rate  : {avg_hit:.2f}%")
        print(f"  Miss Rate : {avg_miss:.2f}%")
        print(f"  Std Dev   : {sd:.4f}")

    print("\nSimulasi selesai.")

if __name__ == "__main__":
    main()