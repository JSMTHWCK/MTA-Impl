import operator
from dataclasses import dataclass

OPS = {
    "<" : operator.lt,
    "<=" : operator.le,
    ">" : operator.gt,
    ">=" : operator.ge,
}

@dataclass(frozen=True)
class Constraint:
    clock: str
    op: str
    const: int

@dataclass(frozen=True)
class Branch:
    prob: float
    resets: frozenset
    target: str

@dataclass(frozen=True)
class Edge:
    action: str
    guard: tuple
    branches: tuple

@dataclass
class MTA:
    clocks: tuple
    locations: tuple
    init: str
    rate: dict
    edges: dict
    goal: frozenset

    def validate(self):
        for l, es in self.edges.items():
            assert l in self.locations
            assert len({e.action for e in es}) == len(es), "actions must be distinct"
            for e in es:
                assert abs(sum(b.prob for b in e.branches) - 1) < 1e-12
                for b in e.branches:
                    assert b.target in self.locations
                    assert b.resets <= set(self.clocks)
        assert all(self.rate[l] > 0 for l in self.locations)
