# Babur et al. (2024)

**Neural responses to social rejection reflect dissociable learning about relational value and reward**

Babur, B. G., Leong, Y. C., Pan, C. X., & Hackel, L. M. (2024). Neural responses to social rejection reflect dissociable learning about relational value and reward. *Proceedings of the National Academy of Sciences*, *121*(49), e2400022121. https://doi.org/10.1073/pnas.2400022121

2024 · peer-reviewed journal · [DOI: 10.1073/pnas.2400022121](https://doi.org/10.1073/pnas.2400022121) · [code/repository](https://osf.io/zc8er/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The same feedback supported two simultaneous beliefs, one about the participant's standing in a partner's eyes and one about the chance of a rewarding interaction, and these were carried by different signals, with regions usually associated with social rejection tracking updates to standing and ventral striatum tracking outcome value. Responses to rejection may therefore reflect belief updating about relational value rather than pain or reward as such.

**Research question (LLM generated):** Whether social acceptance and rejection teach people about how much others value them separately from whether the interaction pays off.

**Study focus (LLM generated):** Learning about relational value and reward from social acceptance/rejection; social affiliation learning

**Task description:** Participants repeatedly chose between two Decider avatars to try to match with for an economic trust game. Feedback revealed how highly the chosen Decider ranked the participant relative to other players (relational value) and whether they successfully matched (rewarding outcome), with rank and match probability orthogonally manipulated across Decider types.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (Decider partners); rank feedback (relational value cue) and match/no-match acceptance outcomes (reward cue) |
| Target (learns about) | Other (Decider partners); how much others value the participant (relational value as internal model) and probability of rewarding interaction outcomes |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | w (weight on rank-based vs outcome-based value), β (inverse temperature) |
| θ, social parameter | w |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (8 Deciders; 4 with explicit rank feedback, 4 with hidden rank feedback)

**Agent constellation:** Group [medium confidence] (Participant repeatedly chose between pairs drawn from a pool of 8 'Decider' partners across many rounds (multi-partner rounds); Deciders were in reality computer-generated rather than live humans (participants were told they were prior real participants), so this is a simulated multi-partner social learning structure closest to the Group category rather than a single fixed dyadic partner.)

**Topic (LLM generated):** Self in the social world; Affective, moral and prosocial learning; Social exchange; Social approval and self-esteem; Social affiliation and relational value; Partner choice

**Agent goal:**

- Prediction: Predicting whether the chosen Decider will match with the participant on this round (a belief distribution over match probability, generating reward prediction/model-update signals).
- Inference: Inferring one's own rank in the Decider's eyes on hidden-rank trials, from how many other Responders were matched.
- Evaluation: Combining the relational-value belief and the outcome belief into a single weighted value for each Decider (weighting parameter w, median 0.52).
- Action / policy: Choosing which of two Deciders to try to match with on each round.

**Partner type:** artificial (The eight 'Deciders' were presented as prior human participants who had read the participant's profile, but the paper states their responses were computer generated from fixed rank and match-probability contingencies.)

**Setting:** lab

**Stimuli:** Avatars (gender-matched), rank feedback (numerical rank 1st-8th), match/no-match outcome, trust game point allocation

**Keywords:** social rejection, reinforcement learning, fMRI, computational modeling

### Main results and effect sizes

- Main Results:
- Participants chose partners based on both relational value and rewarding outcomes; hybrid model best fit (protected exceedance probability = 1; median w = 0.52)
- Rank feedback predicted stay/switch choices (b = 0.21, SE = 0.06, z = 3.56, OR = 1.23)
- Outcome feedback predicted stay/switch choices (b = 0.22, SE = 0.05, z = 4.23, OR = 1.24)
- Unsigned rank model updating correlated with BOLD in social rejection network (dACC, vACC, AI, vlPFC) at pFWE < 0.05
- Signed outcome updating correlated with bilateral VS BOLD at pFWE < 0.05
- RSA: neural similarity in rejection network predicted subjective perceptions of being liked (M = 0.11, SD = 0.20, t(39) = 3.59)
- RSA: trial-by-trial rank belief similarity predicted neural pattern similarity (M = 0.01, SD = 0.02, t(39) = 3.08)
- RSA: trial-by-trial outcome belief similarity predicted neural pattern similarity (M = 0.03, SD = 0.03, t(39) = 5.17)
- Ratings of being liked influenced by rank (F(1,41) = 20.39, $\eta^2_p$ = 0.33) and outcome (F(1,41) = 13.76, $\eta^2_p$ = 0.25)
- Voxel importance overlap (Decider-Rank vs Decider-Outcome) predicted individual differences in subjective rating bias (r = 0.57)

**Effect sizes:**

- Main Results:
- Participants chose partners based on both relational value and rewarding outcomes; hybrid model best fit (protected exceedance probability = 1; median w = 0.52)
- Rank feedback predicted stay/switch choices (b = 0.21, SE = 0.06, z = 3.56, OR = 1.23)
- Outcome feedback predicted stay/switch choices (b = 0.22, SE = 0.05, z = 4.23, OR = 1.24)
- Unsigned rank model updating correlated with BOLD in social rejection network (dACC, vACC, AI, vlPFC) at pFWE < 0.05
- Signed outcome updating correlated with bilateral VS BOLD at pFWE < 0.05
- RSA: neural similarity in rejection network predicted subjective perceptions of being liked (M = 0.11, SD = 0.20, t(39) = 3.59)
- RSA: trial-by-trial rank belief similarity predicted neural pattern similarity (M = 0.01, SD = 0.02, t(39) = 3.08)
- RSA: trial-by-trial outcome belief similarity predicted neural pattern similarity (M = 0.03, SD = 0.03, t(39) = 5.17)
- Ratings of being liked influenced by rank (F(1,41) = 20.39, $\eta^2_p$ = 0.33) and outcome (F(1,41) = 13.76, $\eta^2_p$ = 0.25)
- Voxel importance overlap (Decider-Rank vs Decider-Outcome) predicted individual differences in subjective rating bias (r = 0.57)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (Decider partners) [social] |
| Source content | outcome (rank feedback revealing relational value; match/no-match acceptance outcome) [social] |
| Target type | other (Decider partners) [social] |
| Target content | state (mental state; how much others value the participant — relational value) **and** outcome (probability of rewarding acceptance) [social] |

## Algorithmic level

**Winning model:** Bayesian belief updating (2 belief distributions: rank ~ Normal, outcome ~ Beta; weighted average choice rule with w and $\beta$)

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / prediction error learning (dual-process: Bayesian model updating for relational value + Bayesian reward learning for outcomes)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- w: weighting parameter for combining rank-based value and outcome-based value (0 = outcomes only, 1 = ranks only) [S]; median = 0.52, mean = 0.48
- $\beta$: inverse temperature (softmax); median = 1.51, mean = 2.46

**Update rule (LLM generated):**

```text
α_{i, t+1} = α_{i, t} + pos [Eq. 1, Materials and Methods 'Computational Model']; β_{i, t+1} = β_{i, t} + neg [Eq. 2] (Beta(α, β) belief over the probability of acceptance by Decider i; pos = 1, neg = 0 for acceptance, pos = 0, neg = 1 for rejection); rank beliefs: prior combined with a normal likelihood N(M, 1) centred on the rank received (averaged over possible ranks on rank-hidden trials) to give the posterior (described in words); EV = w(KV) + (1 − w)RV [Eq. 3]; p_{i, t} = exp(β × EV_{i, t}) / Σ_j exp(β × EV_{j, t}) [Eq. 4]; SI Appendix alternative: (p_1, …, p_k) | (x_1, …, x_k) ∼ Dirichlet(α_1 + x_1, …, α_k + x_k)
```

**Social term (LLM generated):**

```text
EV = w(KV) + (1 − w)RV [Eq. 3]: KV = expected value based on the partner's inferred rank of the participant (relational value), RV = mean of the outcome (acceptance) distribution; w = weighting parameter (median 0.52)
```

**Social parameter(s):** w — weighting parameter determining relative reliance on relational value (rank-based beliefs about how much others value the participant) vs. rewarding outcomes (match probability) when choosing social partners

**Social parameter, fitted value:** w = 0.48

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Hybrid (w free) | Bayesian belief updating | 2 | BMS (protected exceedance probability) |
| Outcome only (w = 0) | Bayesian belief updating | 1 | BMS (protected exceedance probability) |
| Rank only (w = 1) | Bayesian belief updating | 1 | BMS (protected exceedance probability) |

**Comparison metric:** Bayesian Model Selection (BMS) with protected exceedance probability; log model evidence via Laplace approximation

**Fitting method:** individual-level-fit (maximum a posteriori estimation per participant)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) + RSA

**Analysis type:** both (whole-brain parametric modulator analyses + ROI analyses using 10mm spheres from meta-analysis coordinates)

**Contrasts:**

- Unsigned rank model updating > baseline (dACC, vACC, AI, vlPFC, caudate, STS) — pFWE < 0.05
- Signed outcome updating (positive) > baseline (bilateral VS, mOFC) — pFWE < 0.05
- Negative signed outcome updating > baseline (bilateral TPJ/supramarginal gyrus) — pFWE < 0.05
- RSA: Decider identity encoding in social rejection network ROI
- RSA: trial-by-trial rank belief similarity and outcome belief similarity with neural pattern similarity
- ROI analyses in dACC [8, 24, 24] and vACC [4, 36, -4] from meta-analysis

**Key regions:** OFC, dACC, ACC, TPJ, AI

**Regions, atlas parcels of the reported peaks (LLM generated):** ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| ROI from meta-analysis — dACC | 8 | 24 | 24 |
| ROI from meta-analysis — vACC | 4 | 36 | -4 |

## Study methodology, limitations and future directions

**Study design:** experiment (relational value (rank given by Deciders) and reward outcome (probability of matching) manipulated orthogonally/independently in a social matching game (fMRI))

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults

**Sample size:** N = 42 (40 planned for fMRI; 2 replaced due to scanner issues but included in behavioral analyses; 22 females; age 22.36 +/- 4.60 years); all right-handed, English fluent, no psychiatric/neurological history

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (A Bayesian model tracked beliefs about rank (relational value) and matching (reward); model-derived trial-by-trial signals were used as fMRI regressors dissociating social-rejection-network (relational-value updating) from ventral striatum (reward updating), characterizing behavior/neural coding rather than comparing fitted parameters across groups.)

**Code / repository:** [https://osf.io/zc8er/](https://osf.io/zc8er/)

**Limitations (from the paper):**

- The present model did not incorporate any parameters that would allow individual differences in updating beliefs
- the only individual differences modeled concerned how participants combined rank and outcome information in choice. The present model thus reflects an ideal observer model regarding updating. Future work can extend the model by incorporating systematic deviations from an ideal observer, which might further explain individual differences in idiosyncratic perceptions as reported at the end of the task."
- Authors advise caution interpreting null results for social pain hypothesis
- TPJ activation for negative outcomes could reflect social pain or mentalizing computations — ambiguity acknowledged.

**Future directions (from the paper):**

- By dissociating neurocomputational bases of learning, the present work provides a basis for future work testing learning computations that support adaptive social behavior in healthy populations or maladaptive social behavior in psychopathology.
- By identifying how people use social feedback to guide their choices, these findings can inform, in future work, how individuals learn to affiliate with others in everyday life.
- We advise caution when interpreting null results, and it remains possible that these regions may encode pain responses.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- coordinates_peak: MEDIUM confidence — ROI coordinates are from a prior meta-analysis and clearly reported; whole-brain peak coordinates are NOT reported as numerical values in main text or supplement (only shown in figures)
- preregistered: LOW confidence — no mention of preregistration found in paper or supplement

## Task figure

![Task figure](../task_figures/a2cdcaf4b59eacb91.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a2cdcaf4b59eacb91_s1` · [Open this study on the review website](../index.html#paper/babur2024a)
