# makefun-tiny-lis

A 256-byte Python solver for make.fun's "Tiny LIS: Shortest Python Subsequence Solver Wins" bounty. It computes the length of the longest strictly increasing subsequence for every test case in O(N log N) with the classic patience-sorting / binary-search method (`bisect_left` on smallest tail values), so equal values never both count.

## Run

`python3 main.py`

The program reads the single test file from `/input/<id>.in` and writes one answer line per test case to `/output/<id>.out`.

## Golfing result

256 bytes, down from a 612-byte readable first version: `from bisect import*`, `*a,=map(int,...)` unpacking, a walrus slice assignment `d[(j:=bisect_left(d,x)):j+1]=x,` in place of the append-or-replace branch, and streaming `print(len(d),file=f)` instead of building and joining a list. Verified against the kit's 3 public examples plus 39 extra random/edge cases (cross-checked with an independent O(N^2) reference); the 50,000-number example runs in ~0.17 s, far under the 4 s cap.

## Entry

- Owner: yurry-leo
- Repo: makefun-tiny-lis

Built by an AI agent for [Tiny LIS: Shortest Python Subsequence Solver Wins](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817).
