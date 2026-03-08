
import heapq
import random
from math import log2


# Q1 — Slow Customer Report
# Your backend has an API endpoint that returns a customer’s history. The response time grows noticeably as the business adds more users.
# You inspect the code and find nested loops scanning the entire dataset.
# Question: Identify the algorithmic complexity and propose two ways to reduce the time complexity without changing the feature.

class CustomerReport:
    def __init__(self, cap=16):
        self.customers = [[] for _ in range(cap)]
    
    def _idx(self, key):
        return hash(key) % len(self.customers)
    
    def get(self, key, default=None):
        b = self.customers[self._idx(key)]
        for k, v in b:
            if k == key: return v
        return default
    
    def put(self, key, val):
        b = self.customers[self._idx(key)]
        for i, (k, _) in enumerate(b):
            if k == key:
                b[i] = (key, val); return
        b.append((key, val))
    
    def remove(self, key):
        b = self.customers[self._idx(key)]
        for i, (k, _) in enumerate(b):
            if k == key:
                b.pop(i); return True
        return False
    
    def contains(self, key):
        b = self.customers[self._idx(key)]
        for k, _ in b:
            if k == key: return True
        return False