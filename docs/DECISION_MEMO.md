# Decision memo: fastest low-barrier contribution path

## Decision

Build the open-data benchmark and reproducibility layer first.

Do **not** start with wet-lab mutation screening, disease claims, RF-actuation
ideas, or a startup deck. The fastest credible contribution is an artifact that
helps the existing field move faster without pretending to replace the labs.

## Why this path wins

| Path | Speed | Cost | Credibility | Misuse risk | Verdict |
|---|---:|---:|---:|---:|---|
| Open-data benchmark + figure reproduction | high | low | medium → high after Gate 1 | low | do first |
| Signal-processing / metric-normalization tooling | high | low | medium | low | do first/second |
| Structure/MD feature triage for EYFP warm T1 | medium | low-medium | medium if tied to reproduced data | low-medium | do after Gate 1 |
| Wet-lab variant screening | low | high | high only with partner | medium | partner-only |
| RF biological actuation | medium | medium | risky | high | do not pursue |
| Disease/clinical product | low | very high | low now | medium-high | too early |

## Why someone may care

The field has three live but different platforms. A shared benchmark prevents
category mistakes, accelerates reproduction, helps grant teams, and gives labs a
neutral way to see what is already known versus what remains speculative.

## First buyer / collaborator logic

The first "customer" is probably not a paying customer. It is a lab or grant
team that sees the repo and says: this saves us time, makes our baseline clearer,
or gives a student/postdoc a clean starting point. Cash can follow through
consulting, subawards, SBIR/STTR, or instrument/software partnerships only after
Gate 1.

## The build-first artifact

The first public milestone should be:

> A repo that validates published baseline records, reproduces one flagship
> MagLOV figure, and documents safety scope + invalid-comparison guards.

That is enough to support serious outreach without overclaiming.
