# EYFP high-temperature triage — ranked, falsifiable hypotheses

**Goal:** candidate perturbations to push EYFP triplet-qubit operation toward
physiological temperature by suppressing thermal spin-lattice relaxation (T1),
which the paper fits as `1/T1 = A·T + B·T⁷` (direct + Raman).

**Honesty clause baked in:** the paper says the *exact* microscopic relaxation
mechanism is not yet pinned down. So every item below is a HYPOTHESIS with a
declared test and a kill condition, not a claimed fix. The molecular-qubit
literature (low-frequency optical phonons / flexible motifs drive T1; rigidity
helps) motivates the ordering but does not prove EYFP behaves identically —
that translation is itself an open inference.

This file is the deliverable you hand a collaborator. It must stay short,
ranked, and testable. If a domain expert reads it and says "obvious / we already
have this internally," that's GATE 3 failing — pivot to cross-platform analysis
tooling instead.

## Category A — chromophore-pocket rigidity (highest priority)

Rationale: reduce low-frequency vibrational freedom feeding the spin-phonon bath.

| # | Perturbation | Predicted effect | Cheap in-silico test | Kill condition |
|---|---|---|---|---|
| A1 | Mutations that tighten β-barrel packing near the chromophore | longer T1 at warm T | MD pocket-RMSF drop + NMA low-freq mode shift | no RMSF/low-freq-mode change vs WT |
| A2 | Rigidifying H-bond network around the phenolate | narrower ODMR linewidth at higher T | QM/MM ZFS sensitivity + MD H-bond occupancy | ZFS unaffected AND flexibility unchanged |
| A3 | Proline/glycine swaps in flexible loops gating the pocket | reduced conformational entropy | MD backbone-dihedral variance | introduces misfolding in structure prediction |

## Category B — local proton / solvent environment (secondary)

Rationale: the paper flags deuteration of nearby protons for *low-temp* T2; here
the question is whether reducing local proton density / water access helps warm T1.

| # | Perturbation | Predicted effect | Cheap in-silico test | Kill condition |
|---|---|---|---|---|
| B1 | Reduce solvent-accessible protons near chromophore | modest T1 gain | MD water-occupancy in pocket | pocket already dehydrated in WT |
| B2 | (Wet, partner-only) selective deuteration | low-temp T2 gain (per paper) | n/a — flag as wet test | — |

## Category C — chromophore / scaffold family swap (longer shot)

Rationale: if native EYFP can't reach 37 °C, a different FP family with a more
favorable triplet manifold + OADF-compatible readout may beat forcing EYFP.

| # | Perturbation | Predicted effect | Cheap in-silico test | Kill condition |
|---|---|---|---|---|
| C1 | Screen FP families with reported reverse-ISC / delayed fluorescence | OADF-compatible alt qubit | literature triage + structure priors | no FP family shows usable triplet readout |

## What NOT to claim
- Not "just deuterate" — that's a low-temp T2 lever, not the warm-T1 fix.
- Not "just change compartment" — no evidence it's the primary warm-T fix.
- Not "this mutation will work" — output is a *ranked test order with reasons*.
