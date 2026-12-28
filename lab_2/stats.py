import math

class StationStats:
    __slots__ =("_min", "_max", "_sum", "_count")
    def __init__(self, value):
        self._min=value
        self._sum=value
        self._max=value
        self._count=1
    
    def update(self, value ):
        if value < self._min:
            self._min = value
        elif value > self._max:
            self._max = value
        self._count += 1
        self._sum+=value

    def merge(self, other):
        if other._min<self._min:
            self._min=other._min
        if other._max>self._max:
            self._max=other._max
        self._sum+=other._sum
        self._count+=other._count
    @property
    def min(self):
        return self._min/10
    @property
    def max(self):
        return self._max/10
    @property
    def count(self):
        return self._count
    @property
    def mean(self):
        mean_val= self._sum/self._count
        return math.floor(mean_val + 0.5) / 10
    def __repr__(self):
        return f"{self.min:.1f};{self.mean:.1f};{self.max:.1f}"
    