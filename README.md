# The first query saving in envy-free cake cutting

Mack Grenfell · v2 · 17 December 2026

[Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Finite checks](checks/check.py) · [Citation](#citation)

A deterministic protocol must work for every valuation profile and every legal sequence of cut replies. We measure its cost on runs where all valuations agree. For three agents, the minimum number of queries depends on the allowed additive envy as follows.

| Tolerance | Queries |
| --- | ---: |
| 0 to below 1/7 | 6 |
| 1/7 to below 1/5 | 5 |
| 1/5 to below 1/3 | 4 |
| 1/3 to below 1 | 3 |
| 1 or more | 0 |

For n ≥ 3 the first saving occurs at 1/(3n−2). The paper gives a sequence of exact costs, the first saving under an equal-value requirement and the limiting cost per holder for fixed positive tolerance below one. It leaves the three-agent worst case over heterogeneous profiles unresolved.

For prescribed equal-length divisions into finite unions of intervals, a separate result identifies the minimum number of interval queries certifying a tie. This number depends on the cyclic order of the owners. The NP-completeness result uses a variable number of owners. Its positive tolerance depends on the instance.

## Contributions and review

This preprint is primarily AI-generated. OpenAI Codex developed the arguments from a supplied note, checked prior work, wrote the paper and ran the computations. Additional Codex and Gemini Neon reviews of an earlier draft identified clarifications and suggested stronger results. The final extensions were developed during revision. The paper has no independent human review or formal proof verification.

## Correction to reference 8

Version 2 adds the names of the eleven contributors omitted from reference 8 in [v1](https://github.com/macklpgr/interval-certificates/releases/tag/v1). No theorem, proof or computation changed.

The contributors to [*Tight Deterministic Bounds for Exact Envy-Free Cake Cutting*](https://hexagonmath.org/2612.00180v3), in the order given there, are Haris Aziz, Simina Brânzei, Alireza Farhadi, MohammadTaghi Hajiaghayi, Simon Mackenzie, Ariel D. Procaccia, Alexandros Psomas, Prasanna Ramakrishnan, Nisarg Shah, Mashbat Suzuki and Qilin Ye.

## Reproduction

Use a current TeX Live distribution with the packages listed in the preamble, including mathpazo and microtype. The bibliography is embedded. Run from this directory with Python 3.9 or later.

```sh
cd paper
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
cd ..
python3 checks/check.py
```

The standard-library script compares directed cycle decomposition to exact integer elimination on candidate interval sets. It covers 58 cyclic words of lengths two through six up to relabelling, keeping the starting position. For 3 through 100 agents it checks the arithmetic of 1,158 cost plateaus and the distribution of cuts and evaluations in 98 equal-share protocols. These finite checks supplement the proofs and do not test arbitrary protocols.

## Citation

[Mack Grenfell](https://orcid.org/0009-0009-6690-5121) (contributor). *The first query saving in envy-free cake cutting*. Preprint, 2026. [GitHub release v2](https://github.com/macklpgr/interval-certificates/releases/tag/v2).

The text is primarily AI-generated. The [citation file](CITATION.cff) lists names for contributor credit only.

[Source and checks at v2](https://github.com/macklpgr/interval-certificates/tree/v2) · [Version 2 PDF](https://github.com/macklpgr/interval-certificates/releases/download/v2/interval-certificates.pdf) · [Original release PDF](https://github.com/macklpgr/interval-certificates/releases/download/v1/interval-certificates.pdf)

SHA-256 of the v2 PDF

`98be5c522390011a4a10d0b7cbf18cb042f2e471713ab54168e151465a612217`
