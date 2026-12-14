# Davis (2025)

**Computational and electrophysiological mechanisms underlying social norm learning in humans**

Davis, A. N. (2025). *Computational and electrophysiological mechanisms underlying social norm learning in humans* [Doctoral dissertation, Icahn School of Medicine at Mount Sinai].

2025 · thesis (doctoral dissertation)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: EEG / intracranial · neural, Clinical or lesion, Behavioral economics / Economics, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Prefrontal regions tracked the offer itself and whether it violated the current expectation, but no region carried the norm update or the updated norm, so the cortical recordings support a role in evaluating offers against a standard more than in revising the standard. The absence of an update signal is informative given that the same paradigm showed such signals in midbrain dopamine neurons.

**Research question (LLM generated):** Which prefrontal regions carry the components of fairness norm learning during a bargaining game, recorded directly from the human cortex.

**Study focus (LLM generated):** Social norm learning — roles of ACC, AIC, OFC, and dmPFC in encoding trial-level and subject-level norm learning variables (offers, outcomes, norm violations, indifference point, initial norm).

**Task description:** Epilepsy patients undergoing seizure monitoring played an iterated Ultimatum Game (accept/reject splits of \$20 from human or computer avatars, 30 trials per block) during intracranial EEG (iEEG/sEEG) recording from prefrontal cortices.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (human avatar proposers); the sequence of monetary offers they make |
| Target (learns about) | Own internal fairness norm (the expected offer), updated from experienced offers |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | β (inverse temperature), f0 (initial norm), ε (norm adaptation rate); α fixed to the group mean |
| θ, social parameter | epsilon |

## Computational level

**Players:** Single agent (participant as responder), dyadic against a series of human avatar partners, plus a computer-avatar control block

**Agent constellation:** Dyadic-interactive (Chapter 3: same iterated Ultimatum Game structure (human/computer avatar proposers, participant accepts/rejects) recorded via intracranial EEG in epilepsy patients.)

**Topic (LLM generated):** Norms, conformity and collective influence; Social exchange; Norm learning; Fairness and inequity; Punishment and sanctioning

**Agent goal:**

- Prediction: Predicting the magnitude of the upcoming offer, held as the evolving internal norm and updated by the norm prediction error.
- Evaluation: Evaluating each offer's Fehr-Schmidt utility against the current norm (norm violation), which determines whether it is judged fair enough to accept; the subjective indifference point summarizes this at the session level.
- Action / policy: Accepting or rejecting each proposed split, where rejection enforces the norm at a cost to oneself.
- Rule acquisition: Acquiring the prevailing fairness norm for the block, including the initial norm f0 estimated per participant, from the sequence of experienced offers.

**Partner type:** artificial (Fictional avatars: one 30-trial block of 'human' avatars varying in name, gender and physical characteristics, and one 30-trial block with a 'computer' avatar. Offers were pseudorandomized between \$1 and \$9 in both blocks.)

**Setting:** lab

### Main results and effect sizes

- Offer size predicted acceptance (logistic regression b = 0.60 +/- 0.057); condition and offer x condition not significant. No condition difference in rejection rate, RT or mood. Mood higher after accepted than rejected trials in both conditions. RW with fixed alpha won the 9-model BIC comparison; parameter recovery good. nPE correlated with subsequent mood. ACC delta/theta post-split-reveal encoded offer with a condition interaction; OFC delta/theta encoded offer; dmPFC broad gamma encoded offer and norm violation. No ROI encoded nPE or the updated norm post-split-reveal.

**Effect sizes:**

- nPE-mood Pearson r = 0.28 (95% CI 0.16-0.38); mixed-effects nPE on mood b = 0.30 +/- 0.063. ACC delta/theta offer b = -1.9e-02 +/- 5.2e-03, condition b = -1.4e-01 +/- 4.1e-02, interaction b = 2.8e-02 +/- 7.4e-03. OFC delta/theta offer b = -1.1e-02 +/- 4.2e-03. dmPFC broad gamma offer b = -3.7e-03 +/- 1.0e-03, norm violation b = -2.4e-03 +/- 7.3e-04. Subject-level: indifference point vs AIC intra-regional beta coherence r = 0.60 (95% CI 0.13-0.85); initial norm vs dmPFC delta/theta coherence r = -0.51 (95% CI -0.74 to -0.19).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (human/computer avatar partner) [social] |
| Source content | outcome (monetary offer split) [social] |
| Target type | self (own internal fairness norm) [social] |
| Target content | state (mental state; internal norm expectation for fairness) [social] |

## Algorithmic level

**Winning model:** Same as Study 1: RW: fixed alpha (Rescorla-Wagner norm adaptation model with variable initial norm and fixed alpha).  Formula: f_i = f_{i-1} + epsilon * (s_i - f_{i-1})  Utility: U(s_i) = s_i - alpha * max{f_i - s_i, 0}  Choice: P(accept) = exp(beta * U) / (1 + exp(beta * U))  Fitted values (human): temperature = 5.62 +/- 1.77, initial norm = 13.99 +/- 0.97, norm adaptation rate = 0.077 +/- 0.046 Fitted values (computer): temperature = 6.46 +/- 2.22, initial norm = 12.77 +/- 1.37, norm adaptation rate = 0.039 +/- 0.023

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (norm prediction error)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Update rule (LLM generated):**

$$
f_i = f_{i-1} + \epsilon  (s_i - f_{i-1}); U_i(s_i) = s_i - \alpha  \cdot  max{f_i - s_i, 0}; p_i(s_i) = e^{\beta U_i(s_i)} / (1 + e^{\beta U_i(s_i)})
$$

**Social term (LLM generated):**

```text
The internal fairness norm f_i is updated from the proposer's offer s_i by the norm prediction error (s_i − f_{i−1}); the norm enters utility through α · max{f_i − s_i, 0} (pp. 34–35); fitted separately for human and computer proposer blocks
```

**Social parameter(s):** epsilon (norm adaptation rate) [S] — governs how much each social offer updates the internal fairness norm; f_0 (initial norm) [S] — initial expectation for fairness; alpha (sensitivity to disadvantageous inequality) [S] — though fixed across group

**Social parameter, fitted value:** epsilon

**Comparison metric:** - Metric: BIC (sum across group)
- RW: fixed alpha had lowest total BIC
- How model fit: individual-level fit
- Data type fit to: choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** None (iEEG, not fMRI)

**Analysis type:** ROI (clinically placed depth electrodes in 4 prefrontal regions)

**Contrasts:**

- Post-split reveal: offer, nPE, updated norm, norm violation predicting delta/theta and broad gamma power per ROI
- Pre-split reveal: previous outcome, previous norm, previous norm violation predicting beta and delta/theta power per ROI
- Intra-regional coherence correlated with indifference point (AIC beta) and initial norm (dmPFC delta/theta)

**Key regions:** mPFC, dmPFC, OFC, ACC, AI

### Peak coordinates (MNI)

Unavailable — individual electrode MNI coordinates not reported as peak coordinates in tables; only visualized in Figure 3-1A.

## Study methodology, limitations and future directions

**Study design:** experiment (partner identity in Ultimatum Game (human vs computer avatar); offer size varied across trials)

**Field of study:** Behavioral economics / Economics, Neuroscience

**Method:** Intracranial EEG (iEEG/sEEG); behavioral.

**Population:** clinical (M=39.2)

**Sample size:** N = 23 (9 men, 14 women, mean age 39.2 +/- 3.05); all with drug-resistant epilepsy. 4 sessions excluded for failing behavioral criteria, leaving N = 19 for analysis (7 men, 12 women, mean age 38.6 +/- 3.30). 92 ACC electrodes, 39 AIC electrodes, 144 OFC electrodes, 142 dmPFC electrodes retained.

**Publication type:** thesis (doctoral dissertation)

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Model-derived nPE valence was encoded by substantia-nigra dopaminergic neurons and prefrontal power during human but not computer avatar trials; subject-level parameters (initial norm, indifference point) correlated with dmPFC/AINS coherence, and fitted norm expectations were higher for human than computer partners.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Study 1: "largely male and of advanced age"
- "all have PD, which is characterized by behavioral rigidity, mental inflexibility, and reduced ability to switch cognitive strategies"
- "limited in its sample size"
- single-unit data "not as readily available for comparison"
- Study 2: "epilepsy can be characterized by low openness and high neuroticism"
- "limited in both sample size and electrode coverage since depth electrodes are implanted solely by clinical indication"
- "antiepileptic medication dosages are often temporarily reduced"
- General: "impossible to capture the authenticity of true human-human interactions with behavioral paradigms that only incorporate human-human avatar interactions

**Future directions (from the paper):**

- A natural next line of questioning becomes, do any of these regions communicate with one another to support social norm learning during this period? ... by hypothesis-driven, directional, cross-regional and cross-spectral analyses... we may better characterize, with direct neural evidence, how these regions work together to facilitate social norm learning and belief updating.
- This limitation in social authenticity can be mitigated by making human avatars appear as realistic as possible, or in the best-case scenario, by having participants play with other human beings... exploitation of future opportunities to do so could afford an even more naturalistic approximation of how we learn social norms during social interactions in the real world.
- To mitigate the confounds of disease state and symptoms in decision making research, both for the present research and beyond, it may be helpful to include behavioral data collection from healthy, demographically matched controls by default within the design of any study in which participants include patients with PD or epilepsy.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- coordinates_peak: LOW — electrode locations visualized in MNI space but individual peak coordinates not tabulated
- parameter recovery details for Study 2: MEDIUM — stated "significantly correlated" but individual r-values not reported per parameter
- Chapter 3 manuscript status: MEDIUM — described as "in preparation, " not yet peer-reviewed

---

Study ID `ac43c16de65d32bf5_s2` · [Open this study on the review website](../index.html#paper/davis2025a)
