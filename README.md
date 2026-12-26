# The range of balanced excited random walks and a zero-one law in the plane

Zenodo: [doi:10.5281/zenodo.25566179](https://doi.org/10.5281/zenodo.25566179) (all versions).

Yitzchak Shmalo

A walk on the square lattice takes a fair horizontal step when it leaves a site for the first time and a fair vertical
step on every later departure. R_t is the number of sites visited by time t. The paper proves that

    c t / ((log t)^2 (log log t)^3) <= R_t <= C t / log log t

for all large t, almost surely, and that the walk visits every site infinitely often with probability zero or one. This
answers Open Problems 1.2, 1.3, 1.7 and 1.8 of Angel, Holmes and Ramirez (Ann. Probab. 51, 2023). Whether the walk is
recurrent remains open. The lower bound is a case of an estimate for walks on Z^d with one symmetric law for the first
departure from a site and another one for the later departures.

## Contents

- `paper.tex`, [`paper.pdf`](paper.pdf): the paper.
- `src/range_simulation.py`: simulation of the range of the walk in the plane.
- `src/range_output.txt`: its output for t up to 2^20 and 60 runs.

## Running the program

Python 3 is needed.

```
cd src
python range_simulation.py 20 60 1
```

The proofs do not use the simulation.
