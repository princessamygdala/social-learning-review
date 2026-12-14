# Davis et al. (2026), Study 2 of 2

**Single neurons in the human substantia nigra encode social learning signals**

Davis, A. N., Perl, O., Kopell, B. H., Heflin, M., Fu, Q. X., Qasim, S. E., Imtiaz, Z., Kato, A., Na, S., Mikail, N., Mayberg, H. S., Montague, P. R., Saez, I., & Gu, X. (2026). Single neurons in the human substantia nigra encode social learning signals. bioRxiv. https://doi.org/10.64898/2026.09.18.752742

2026 · preprint (bioRxiv, posted 2026-09-20, not peer reviewed); the acknowledgments state the data were also used for a PhD dissertation at Mount Sinai (Davis) · [DOI: 10.64898/2026.09.18.752742](https://doi.org/10.64898/2026.09.18.752742)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](davis2026a.md) · Study 2

Tags: preprint, intracranial · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the encoding of norm prediction error valence is anatomically specific to the substantia nigra, that is, whether putative single units recorded in an adjacent basal ganglia nucleus, the globus pallidus internus, also track norm prediction errors in the same ultimatum-game norm adaptation task.

**Study focus (LLM generated):** norm learning / norm adaptation control experiment: the same ultimatum-game norm adaptation paradigm in a separate cohort with single-unit recording in the globus pallidus internus, to test the anatomical specificity of nPE valence encoding

**Task description:** Five neurosurgical patients (Parkinson's disease or dystonia) undergoing awake DBS surgery targeting the GPi played the same iterated ultimatum game as responder while single units were recorded in the GPi: on each of 30 trials a new fictional human avatar (or, in two sessions, a computer) proposed a split of \$20 giving the participant \$1-\$9, and the participant accepted or rejected. Money was hypothetical; two sessions also included mood ratings.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (sequence of fictional human-avatar proposers; computer proposer in 2 sessions); the offer amount on each trial |
| Target (learns about) | group / social structure: the fairness norm (what proposers typically offer), via the internal norm and norm prediction error |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | ε (norm adaptation rate), β (softmax temperature), f0 (initial norm); α fixed to the SNr cohort group mean |
| θ, social parameter | epsilon, f_0 |
| Y, fit to | choice behavior (binary accept/reject per trial); model-derived nPEs then regressed on single-unit firing rates and on self-reported mood ratings |

## Computational level

**Players:** Single agent (participant as responder), sequential dyadic (a new fictional human-avatar proposer each trial; a 'computer' proposer block in 2 of 7 sessions); no real interacting partner

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Norms, conformity and collective influence; Social exchange; Norm learning; Fairness and inequity

**Agent goal:**

- Prediction: Predicting the size of the next offer, held as the running internal norm f whose deviation from the received offer is the norm prediction error.
- Evaluation: Evaluating the subjective utility of each offer as the offer minus alpha-weighted disadvantageous inequity relative to the internal norm (Fehr-Schmidt utility).
- Action / policy: Choosing to accept or reject each offer via a softmax on the subjective utility.
- Rule acquisition: Acquiring and updating the fairness norm (what proposers typically offer) from the sequence of offers via a Rescorla-Wagner norm adaptation rate, with a separately estimated initial norm.

**Partner type:** artificial (Scripted offers by fictional 'human' avatars (5 human-only sessions) plus a 'computer' block in 2 sessions; no real partner and hypothetical money.)

**Setting:** lab

**Stimuli:** human avatar images with names or a computer icon; numeric proposed splits of \$20; split-result screen; accept/reject buttons; mood-rating face scale (0-100) in the full version

### Main results and effect sizes

- Rejection rate decreased with offer size (logistic regression: offer beta = 1.3 +/- 0.17 on acceptance) with no significant difference between human and computer conditions.
- nPEs were estimated with the RW: fixed alpha model selected in the SNr cohort; no model comparison was run in this cohort. One session in which all offers were accepted could not be modeled (3 of 19 units dropped).
- GPi putative units (n = 16, human condition): no significant effect of nPE valence (beta = 0.18 +/- 0.15), nPE magnitude (beta = -0.013 +/- 0.012) or their interaction (beta = -0.18 +/- 0.094) on firing in the 1000 ms after offer reveal.
- Subset of 8 GPi units matched to the SNr putative DA criteria (firing rate and waveform width): again no significant effects (valence beta = 0.48 +/- 0.27; magnitude beta = -0.0048 +/- 0.021; interaction beta = -0.28 +/- 0.16).
- The computer-condition analysis was not run because only two patients played the computer block.

**Effect sizes:**

- Mixed-model betas +/- SEM: nPE valence 0.18 +/- 0.15 (all 16 units), 0.48 +/- 0.27 (8 matched units); interaction -0.18 +/- 0.094 and -0.28 +/- 0.16; behavior offer beta = 1.3 +/- 0.17. No standardized effect sizes or CIs reported for this cohort.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a new fictional human-avatar proposer each trial; a 'computer' proposer, non-social, in 2 of 7 sessions) [social] |
| Source content | outcome (the proposed split, i.e., the offer amount to the participant) [social] |
| Target type | group / social structure (the population of proposers: what partners typically offer, i.e., the fairness norm) [social] |
| Target content | state (expected offer / internal fairness norm and the norm prediction error) [social] |

## Algorithmic level

**Winning model:** RW: fixed alpha model carried over from the SNr cohort (not re-selected here): U_i(s_i) = s_i - alpha * max{f_i - s_i, 0}; f_i = f_i-1 + epsilon * (s_i - f_i-1); softmax on beta U_i. Free parameters beta, f0, epsilon; alpha fixed. Fitted to each GPi session to derive trial-wise nPEs; no GPi-specific parameter estimates are reported.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule update of an internal fairness norm) combined with a Fehr-Schmidt inequity-aversion utility function and softmax choice; compared against Bayesian observer (conjugate normal) norm updating, static Fehr-Schmidt utility, and Q-learning

**Class:** norm prediction error learning (updating an expectation about others' offers) feeding utility-based accept/reject choice

**MB / MF / Bayesian:** MF (delta-rule update of a norm expectation; the authors describe the nPE as 'model-based' relative to a classic RPE, but the update rule is a Rescorla-Wagner delta rule); the comparison set also included Bayesian and static-utility models

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Same parameterization as row 1 (beta, f0 [S], epsilon [S]; alpha [S] fixed). GPi-cohort parameter estimates are not reported.

**Update rule (LLM generated):**

```text
Utility: Ui(si) = si − α ∙ max{fi − si, 0} (Materials and Methods, 'Computational modeling', Fehr-Schmidt inequality-aversion utility, unnumbered display after line 610). Choice: pi(si) = e^{βUi(si)} / (1 + e^{βUi(si)}) (same section, softmax). Norm update (the learning rule): fi = fi−1 + ε(si − fi−1) (same section, 'In the RW models, the norm is updated as follows'). "Here, the internal norm (fi) at trial i equals the norm at the previous trial (fi-1) plus the product of norm adaptation rate (ε ∈ [0,1]) and the difference between an offer (si) and the internal norm at the previous trial (fi-1), or the nPE." In the selected RW: fixed α model, β, f0 and ε are free and α is fixed to the group mean of α estimated when free.
```

**Social term (LLM generated):**

```text
The learned quantity is the internal fairness norm f, i.e. the expected offer from a social partner, and the prediction error is the norm prediction error nPE = si − fi−1 in fi = fi−1 + ε(si − fi−1). The social preference term is α in Ui(si) = si − α ∙ max{fi − si, 0}, "the participant's unwillingness to accept an offer below the internal norm at that trial. Higher values of α represent greater aversion to unfairness." Partner identity acts on the initial norm f0: fitted means (Table 1) f0 = 14.96 ± 0.86 for human-avatar blocks vs 10.20 ± 2.54 for computer-avatar blocks (mixed model condition effect β = −4.76 ± 2.00, OR = 0.0085); ε = 0.02 ± 0.01 vs 0.08 ± 0.04 (n.s.); β = 4.31 ± 1.43 vs 5.19 ± 3.19. The single-neuron regressor is the valence and magnitude of the model-derived nPE. No GPi-cohort parameter estimates are reported; the model is fitted to each GPi session only to derive the trial-wise nPE regressor.
```

**Social parameter(s):** f0 (initial internal fairness norm: the expected offer from a partner; higher for human than computer avatars); epsilon (norm adaptation rate: how much each partner's offer, via the norm prediction error s_i - f_i-1, updates the norm); alpha (envy / sensitivity to disadvantageous inequity, fixed at the group mean in the selected model). The neural regressor is the sign (valence) and magnitude of the model-derived nPE.

**Social parameter, fitted value:** epsilon, f_0

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RW: fixed alpha (applied only; selected in the SNr cohort) | Rescorla-Wagner norm update with Fehr-Schmidt utility and softmax; f0 free, alpha fixed to the SNr group mean | 3 free (epsilon, beta, f0); alpha fixed | none in this cohort (no model comparison; model chosen from the SNr cohort) |

**Comparison metric:** none in this cohort; the model was inherited from the SNr cohort's comparison (see row 1)

**Fitting method:** individual-level-fit of the inherited RW: fixed alpha model to each GPi session to derive nPEs; sessions with flat choices excluded (1 session); fitting algorithm not named

**Fitted data:** choice behavior (binary accept/reject per trial); model-derived nPEs then regressed on single-unit firing rates and on self-reported mood ratings

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (no fMRI); intracranial single-unit electrophysiology analyzed with model-based mixed-effects regression of z-scored GPi unit firing (1000 ms after offer reveal) on nPE valence, magnitude and their interaction, random effect for unit (human condition only)

**Analysis type:** ROI

**Contrasts:**

- Positive vs negative nPE trials, human condition, all 16 GPi units: valence beta = 0.18 +/- 0.15 (n.s.)
- magnitude beta = -0.013 +/- 0.012 (n.s.)
- interaction beta = -0.18 +/- 0.094 (n.s.)
- Same, 8 waveform- and firing-rate-matched units: valence beta = 0.48 +/- 0.27 (n.s.)
- interaction beta = -0.28 +/- 0.16 (n.s.)

**Key regions:** Globus pallidus internus putative single units (19 sorted; 16 analyzed; 8 matched to SNr DA criteria): no significant encoding of nPE valence or magnitude, in contrast to SNr putative DA units in the main cohort.

### Peak coordinates (MNI)

unavailable — not in main text or supplement

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** other: intracranial single-unit electrophysiology (intraoperative microelectrode recording in the GPi during DBS lead implantation) + behavioral (norm adaptation model applied to choices)

**Population:** clinical: neurosurgical patients undergoing DBS surgery targeting the GPi (3 Parkinson's disease, 2 dystonia), intraoperative (adults; mean 53 years +/- 8.5 (SEM) for the GPi cohort; range not reported)

**Sample size:** GPi cohort: N = 5 (5 men; 3 Parkinson's disease, 2 dystonia; age 53 +/- 8.5 years, mean +/- SEM); 7 recording sessions (5 human-only sessions in 3 patients; 2 human + computer sessions in 2 patients); 1 human session excluded for flat choices and 1 computer session excluded from mood analysis; 19 putative units, 16 analyzed (human condition), 8 in the matched subset

**Publication type:** preprint (bioRxiv, posted 2026-09-20, not peer reviewed); the acknowledgments state the data were also used for a PhD dissertation at Mount Sinai (Davis)

**Preregistered:** Not reported (no preregistration statement; data and code deposited at figshare, https://doi.org/10.6084/m9.figshare.29082671.v2)

**Code / repository:** not reported

**Limitations (from the paper):**

- lack of a statistically significant effect in this population could certainly be related to the limited sample size of recorded units in this region
- this study is limited in its sample size of participants
- this study incorporates data collected from those who played both the human and computer conditions as well as from those who played only the human condition, which creates imbalance in condition exposure
- PD pathology additionally impacts our targeted brain regions, causing hyperactivity in SNr and GPi neurons due to reduced dopaminergic input
- this study does not demonstrate a causal role for these neurons in social norm processing

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- all wc rules 2-9 (MEDIUM: scored for this cohort alone, in which only the inherited model was fitted; the paper-level checks are in row 1); winning_model (MEDIUM: inherited, not selected in this cohort); model_params (LOW: no GPi parameter estimates reported); how_model_fit (MEDIUM: algorithm not named); analysis_type (MEDIUM: single recording site coded as ROI); coordinates_peak (HIGH that none exist for GPi units: S6 Table lists SNr coordinates only); population_age_range (MEDIUM: mean +/- SEM only)

---

Study ID `d8289799a3c4f2e7a_s2` · [Open this study on the review website](../index.html#paper/davis2026b)
