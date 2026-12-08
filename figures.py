from structs import Constraint, Branch, Edge, MTA
from copy import deepcopy

def fig3(r0=1.0, r1=2.0, r2=1.5, r3=1.0, r4=1.0, r5=1.0):
    x = lambda op, c: Constraint("x", op, c)
    E, RX = frozenset(), frozenset({"x"})
    m = MTA(
        clocks=("x",),
        locations=("l0", "l1", "l2", "l3", "l4", "l5"),
        init="l0",
        rate={"l0": r0, "l1": r1, "l2": r2, "l3": r3, "l4": r4, "l5": r5},
        edges={
            "l0": [
                Edge("alpha1", (x("<", 1),), (Branch(1.0, E, "l1"),)),
                Edge("alpha2", (x(">=", 0),), (Branch(0.2, E, "l2"), Branch(0.8, E, "l5"))),
            ],
            "l1": [
                Edge("beta", (x("<", 1),), (Branch(0.5, E, "l0"), Branch(0.5, E, "l4"))),
            ],
            "l2": [
                Edge("gamma1", (x(">", 1), x("<", 2)),
                     (Branch(0.5, RX, "l2"), Branch(0.5, E, "l4"))),
                Edge("gamma2", (x(">", 1), x("<", 2)),
                     (Branch(0.2, E, "l3"), Branch(0.8, E, "l5"))),
            ],
        },
        goal=frozenset({"l3"}),
    )
    m.validate()
    return m

def ex1():
    x = lambda op, c: Constraint("x", op, c)
    E = frozenset()
    m = MTA(
        clocks=("x",),
        locations=("l0", "l1", "l2"),
        init="l0",
        rate=dict(zip(("l0", "l1", "l2"), (1, 1, 1))),
        edges={
            "l0": [
                Edge("alpha1", (), (Branch(1, E, "l1"),)),
                Edge("alpha2", (x("<", 2),), (Branch(1, E, "l2"),)),
            ],
            "l1": [
                Edge("beta1", (), (Branch(1, E, "l0"),)),
            ],
        },
        goal=frozenset({"l1"}),

    )
    m.validate()
    return m

from structs import Constraint, Branch, Edge, MTA

def fig3(r0=1.0, r1=2.0, r2=1.5, r3=1.0, r4=1.0, r5=1.0):
    x = lambda op, c: Constraint("x", op, c)
    E, RX = frozenset(), frozenset({"x"})
    m = MTA(
        clocks=("x",),
        locations=("l0", "l1", "l2", "l3", "l4", "l5"),
        init="l0",
        rate={"l0": r0, "l1": r1, "l2": r2, "l3": r3, "l4": r4, "l5": r5},
        edges={
            "l0": [
                Edge("alpha1", (x("<", 1),), (Branch(1.0, E, "l1"),)),
                Edge("alpha2", (x(">=", 0),), (Branch(0.2, E, "l2"), Branch(0.8, E, "l5"))),
            ],
            "l1": [
                Edge("beta", (x("<", 1),), (Branch(0.5, E, "l0"), Branch(0.5, E, "l4"))),
            ],
            "l2": [
                Edge("gamma1", (x(">", 1), x("<", 2)),
                     (Branch(0.5, RX, "l2"), Branch(0.5, E, "l4"))),
                Edge("gamma2", (x(">", 1), x("<", 2)),
                     (Branch(0.2, E, "l3"), Branch(0.8, E, "l5"))),
            ],
        },
        goal=frozenset({"l1"}),
    )
    m.validate()
    return m

def ex2():
    ex2 = deepcopy(ex1())
    ex2.goal = frozenset({"l0"})
    return ex2


def fig3noconst():
    x = lambda op, c: Constraint("x", op, c)
    E, RX = frozenset(), frozenset({"x"})
    m = MTA(
        clocks=("x",),
        locations=("l0", "l1", "l2", "l3", "l4", "l5"),
        init="l0",
        rate={("l" + str(i)) : 1 for i in range(6)},
        edges={
            "l0": [
                Edge("alpha1", (), (Branch(1.0, E, "l1"),)),
                Edge("alpha2", (), (Branch(0.2, E, "l2"), Branch(0.8, E, "l5"))),
            ],
            "l1": [
                Edge("beta", (), (Branch(0.5, E, "l0"), Branch(0.5, E, "l4"))),
            ],
            "l2": [
                Edge("gamma1", (),
                     (Branch(0.5, RX, "l2"), Branch(0.5, E, "l4"))),
                Edge("gamma2", (),
                     (Branch(0.2, E, "l3"), Branch(0.8, E, "l5"))),
            ],
        },
        goal=frozenset({"l1"}),
    )
    return m