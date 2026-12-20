Exact Denominators Extending Li's Criterion for Hanna's q-Integer Integrality Conjecture

Haobo Ma and Wenlin Zhang, CC BY 4.0.

Build with tectonic note.tex (Tectonic 0.17.0) or run pdflatex note.tex twice.
References are embedded. Python 3.9 or later suffices for python3 verify.py.
Compare stdout with verification.txt.

For b_n as in Theorem 1, differentiation gives n f_n = sum b_j f_(n-j)
over 1 <= j <= n with f_0 = 1. The checker uses rational arithmetic and
compares the running least common multiple of reduced denominators with
the formula for each N from 1 through 24. It checks the factorial residues
at multiples of each obstructing prime in range. It uses e(n)=n and n-1,
all triples in [-3,3]^3 and the additional case (4,1,1) with e(n)=n.
The OEIS term lists come from A181316 and A180606, revision 6, offset 0.

The PDF links the Lean declarations for Hanna's conjecture and Li's
criterion. The exact denominator theorem has a written proof in Section 2.
