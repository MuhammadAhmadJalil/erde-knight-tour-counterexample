"""Verify finite instances of the counterexample to Erde's Conjecture 2."""
import argparse
from collections import deque
from itertools import product
import json
from math import gcd, prod
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def marked(v):
    return (v[0] < 8 or v[0] >= 16) and 1 <= v[1] <= 7


def offsets(r):
    for long_axis in range(r):
        for short_axis in range(r):
            if long_axis == short_axis:
                continue
            for s, t in product((-1, 1), repeat=2):
                d = [0] * r
                d[long_axis], d[short_axis] = 8*s, t
                yield tuple(d)


def verify(r):
    shape = (24, 9) + (2,) * (r-2)
    vertices = set(product(*(range(n) for n in shape)))
    moves = tuple(d for d in offsets(r) if all(abs(x) < n for x, n in zip(d, shape)))
    independent = {v for v in vertices if marked(v)}
    require(len(vertices) == prod(shape), 'Wrong vertex count')
    require(len(independent) == 112 * 2**(r-2), 'Wrong marked count')
    require(len(vertices - independent) == 104 * 2**(r-2), 'Wrong complement count')
    require(len(independent) > len(vertices - independent) + 1, 'No path obstruction')
    adj = {v: [] for v in vertices}
    for u in vertices:
        for d in moves:
            v = tuple(x + dx for x, dx in zip(u, d))
            if v in vertices:
                require(not (u in independent and v in independent), 'Marked-marked edge')
                adj[u].append(v)
    start = (0,) * r
    seen = {start}
    queue = deque([start])
    while queue:
        for v in adj[queue.popleft()]:
            if v not in seen:
                seen.add(v)
                queue.append(v)
    require(seen == vertices, 'Graph disconnected')
    return {'dimension': r, 'vertices': len(vertices),
            'edges': sum(map(len, adj.values()))//2, 'reached': len(seen),
            'marked': len(independent), 'unmarked': len(vertices-independent)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-dimension', type=int, default=6)
    args = parser.parse_args()
    require(args.max_dimension >= 2, 'Dimension must be at least 2')
    require(gcd(1+8, 1-8) == 1, 'Arithmetic hypothesis fails')
    data = json.loads(Path(__file__).with_name('board.json').read_text())
    require(data['shape'] == [24, 9] and data['move'] == [1, 8], 'Invalid board data')
    expected = {v for v in product(range(24), range(9)) if marked(v)}
    stored = [tuple(v) for v in data['marked']]
    require(len(stored) == len(set(stored)) and set(stored) == expected, 'Invalid marked coordinates')
    for r in range(2, args.max_dimension+1):
        print(json.dumps(verify(r)))
    print('PASS: all tested boards connected; marked sets independent; no closed or open tour.')


if __name__ == '__main__':
    main()
