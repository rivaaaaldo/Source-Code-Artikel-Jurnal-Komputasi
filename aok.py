# ============================================================
# Simulasi Cache Memory - Analisis Algoritma Penggantian
# Implementasi Python untuk penelitian akademik
# ============================================================

from collections import OrderedDict, defaultdict
import random

class CacheSimulator:
    """Kelas dasar simulator cache dengan antarmuka seragam."""
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.hits = 0
        self.misses = 0

    @property
    def hit_rate(self) -> float:
        total = self.hits + self.misses
        return (self.hits / total * 100) if total > 0 else 0.0

    @property
    def miss_rate(self) -> float:
        return 100.0 - self.hit_rate

    def access(self, address: int):
        raise NotImplementedError

class LRUCache(CacheSimulator):
    """Least Recently Used - mengeluarkan blok paling lama tidak diakses"""
    def __init__(self, capacity: int):
        super().__init__(capacity)
        self.cache = OrderedDict()

    def access(self, address: int):
        if address in self.cache:
            self.cache.move_to_end(address)  
            self.hits += 1
        else:
            if len(self.cache) >= self.capacity:
                self.cache.popitem(last=False)  
            self.cache[address] = True
            self.misses += 1

class FIFOCache(CacheSimulator):
    """First-In First-Out - mengeluarkan blok yang pertama masuk"""
    def __init__(self, capacity: int):
        super().__init__(capacity)
        self.cache = OrderedDict()

    def access(self, address: int):
        if address in self.cache:
            self.hits += 1
        else:
            if len(self.cache) >= self.capacity:
                self.cache.popitem(last=False)  
            self.cache[address] = True
            self.misses += 1

class LFUCache(CacheSimulator):
    """Least Frequently Used - mengeluarkan blok dengan frekuensi akses terendah"""
    def __init__(self, capacity: int):
        super().__init__(capacity)
        self.cache = {}         
        self.counter = 0

    def access(self, address: int):
        if address in self.cache:
            freq, order = self.cache[address]
            self.cache[address] = (freq + 1, order)
            self.hits += 1
        else:
            if len(self.cache) >= self.capacity:
                victim = min(self.cache, key=lambda k: (self.cache[k][0], self.cache[k][1]))
                del self.cache[victim]
            self.cache[address] = (1, self.counter)
            self.counter += 1
            self.misses += 1

class RandomCache(CacheSimulator):
    """Random Replacement - mengeluarkan blok yang dipilih secara acak"""
    def __init__(self, capacity: int):
        super().__init__(capacity)
        self.cache = set()
        self.cache_list = []

    def access(self, address: int):
        if address in self.cache:
            self.hits += 1
        else:
            if len(self.cache) >= self.capacity:
                victim = random.choice(self.cache_list)
                self.cache.remove(victim)
                self.cache_list.remove(victim)
            self.cache.add(address)
            self.cache_list.append(address)
            self.misses += 1

def generate_references(pattern: str, n: int = 2000, seed: int = 42) -> list:
    """Menghasilkan urutan referensi memori sesuai pola yang diminta."""
    random.seed(seed)	
    refs = []
    if pattern == 'sequential':
        for i in range(n):
            refs.append(i % 128)  
    elif pattern == 'looping':
        hot_set = list(range(8))    
        for i in range(n):
            if random.random() < 0.85:
                refs.append(random.choice(hot_set))
            else:
                refs.append(random.randint(0, 127))
    elif pattern == 'mixed':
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

def run_simulation(cache_size: int = 32, n_accesses: int = 2000,  #
                   n_trials: int = 100) -> dict:
    """Menjalankan simulasi lengkap dan mengembalikan statistik rata-rata."""
    algorithms = {'LRU': LRUCache, 'FIFO': FIFOCache,
                  'LFU': LFUCache, 'Random': RandomCache}
    patterns = ['sequential', 'looping', 'mixed']
    results = {pat: {alg: [] for alg in algorithms} for pat in patterns}

    for trial in range(n_trials):
        for pattern in patterns:
            refs = generate_references(pattern, n_accesses, seed=trial)
            for alg_name, AlgClass in algorithms.items():
                cache = AlgClass(cache_size)
                for addr in refs:
                    cache.access(addr)
                results[pattern][alg_name].append(cache.hit_rate)

    # hitung rata-rata setiap kombinasi
    summary = {}
    for pattern in patterns:
        summary[pattern] = {}
        for alg in algorithms:
            vals = results[pattern][alg]
            avg = sum(vals) / len(vals)
            summary[pattern][alg] = round(avg, 2)
    return summary

if __name__ == '__main__':
    print('=' * 60)
    print('SIMULASI CACHE MEMORY - HIT RATE ANALYSIS')
    print(f'Cache Size: 32 lines | Accesses: 2000 | Trials: 100')
    print('=' * 60)
    results = run_simulation(cache_size=32, n_accesses=2000, n_trials=100)
    algorithms = ['LRU', 'FIFO', 'LFU', 'Random']
    for pattern, data in results.items():
        print(f'\nPola Referensi: {pattern.upper()}')
        print('-' * 40)
        for alg in algorithms:
            print(f'  {alg:<10}: Hit Rate = {data[alg]:.2f}%')
    print('\nSimulasi selesai.')