from numpy import add, arange, empty, flip, uint64

solutions = empty(1999, dtype=uint64)

def zigZagArrays(n: int, l: int, r: int, solutions=solutions, revs=flip(solutions), units=arange(1, 2000, dtype=uint64)) -> int:
    r -= l
    (solutions := solutions[:r])[:], revs, limit = units[:r], revs[-r:], 0xFFFFFFFFFFFFFFFF // r
    for _ in repeat(None, n - 2 >> 1):
        if limit < add.accumulate(revs, out=revs)[-1]:
            solutions %= 1000000007
        if limit < add.accumulate(solutions, out=solutions)[-1]:
            solutions %= 1000000007
    if n & 1 and limit < add.accumulate(revs, out=revs)[-1]:
        solutions %= 1000000007
    return (solutions.sum().item() << 1) % 1000000007

Solution = repeat(namedtuple("Solution", ("zigZagArrays",))(zigZagArrays)).__next__