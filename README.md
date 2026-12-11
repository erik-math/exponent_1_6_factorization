# Implementation of the $O(n^{1/6 + o(1)})$ factoring algorithm

The implementation is made in Magma.
The script main.magma contains the full implementation.

One can either cheat by first searching for the right a,b using p,q and then running the factorization algorithm afterwards with those a,b, or one can loop over a,b as stated in the article.
There is also some support for the very balanced case (i.e. q-p is quite small).

The experiments folders contains scripts and results that were used to create Table 1 and 2 in the paper.
