# Martinez-Saito et al. (2019)

**Action in auctions: Neural and computational mechanisms of bidding behaviour**

Martinez-Saito, M., Konovalov, R., Piradov, M. A., Shestakova, A., Gutkin, B., & Klucharev, V. (2019). Action in auctions: Neural and computational mechanisms of bidding behaviour. *European Journal of Neuroscience*, *50*(6), 3327–3348. https://doi.org/10.1111/ejn.14492

2019 · peer-reviewed journal · [DOI: 10.1111/ejn.14492](https://doi.org/10.1111/ejn.14492)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learning in a market is better captured by adjusting one's bid in the direction the outcome implies than by learning the value of past actions, and the brain carries a corresponding directional signal in dorsal striatum alongside a reward-like error signal. Learning against competitors appears to exploit counterfactual information about what would have worked, not only what was actually obtained.

**Research question (LLM generated):** How people learn what to bid in an auction against other bidders, and whether reward-based reinforcement learning or directional adjustment better describes it.

**Study focus (LLM generated):** Learning to bid in a double auction: trial-and-error learning of the market clearing price from own bid accept/reject outcomes, under three levels of buyer/seller competition

**Task description:** Participants played the role of buyers in a double auction with first-price sealed bids across three market types differing in competition level (seller competition, no competition, buyer competition). On each trial, they selected a bid on a 101-point slider; if their bid exceeded the seller's ask price (and competing buyer's bid in BC), they received profit (10 minus bid); otherwise they received zero.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (competitors' bids/ask prices via market outcome); outcome (binary accepted/rejected + profit) |
| Target (learns about) | World (market clearing price); action/policy (optimal bid per market type) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, σ_a, σ_r, σ_0, k |
| Y, fit to | choice behavior (bid selections) |

## Computational level

**Players:** Single agent (participant as buyer), multi-target (prerecorded human opponents; 1–2 sellers and 0–1 competing buyers depending on market type)

**Agent constellation:** Group [low confidence] (Double-auction bidding against prerecorded (non-live, non-responsive) human opponents assigned by repeated random matching; number of co-market agents varies by condition (1 seller in NC; 2 sellers in SC; 1 seller + 1 competing buyer in BC), so the participant is simultaneously pitted against multiple market agents in 2 of 3 conditions without any live back-and-forth exchange or network structure. Closest fit is Group, but this is a genuine judgment call since opponents do not truly interact/respond and one condition (NC) is strictly 1-v-1.)

**Topic (LLM generated):** Social exchange; Competition [medium confidence]

**Agent goal:**

- Prediction: Predicting whether a candidate bid will be accepted, that is whether it exceeds the seller's ask price and any competing buyer's bid.
- Inference: Inferring the latent market clearing price for each market type from the binary accept/reject history.
- Evaluation: Valuing candidate bids on the continuous bid space, either via reinforcement learning values or via the directional 'nudge' signature.
- Action / policy: Selecting the bid value on each trial and adjusting it up or down after the previous outcome, separately for the seller-competition, no-competition and buyer-competition markets.

**Partner type:** human (Opponents were pre-recorded human subjects replayed by a computer, assigned by repeated random matching; sellers' ask prices and competing buyers' bids were never directly observed.)

**Setting:** lab

**Stimuli:** Market type labels (color-coded), 101-point Likert bid scale, binary outcome feedback (accepted/rejected with profit)

**Keywords:** adaptive learning, internal number line, social competition, striatum, value-based decision-making

### Main results and effect sizes

- DL algorithms fit behavior better than RL algorithms (all DL BIC scores lower than all RL BIC scores)
- 74.99% of trials matched best DL algorithm predictions
- DL-compliance score correlated with profit (r = 0.47, p = 0.011, 95% CI [0.12, 0.71])
- Market discrimination index (MDI) correlated with profit (r = 0.52, p = 0.003, 95% CI [0.20, 0.75])
- Bids decreased over time in SC (β = −0.027, t₅₈₈ = −4.44, p = 5.4×10⁻⁶) and increased in BC (β = 0.086, t₅₈₇ = 14.264, p = 4×10⁻⁴⁰)
- Bayesian model comparison of neural data: P_exc(DL) = 0.95 > P_exc(RL) = 0.05 (BF > 19)
- DS signal in posterior putamen (T = 7.90, MNI: −30, −10, 8; FWER p < 0.001)
- Pseudo-RPE signal in NAcc/anterior putamen (T = 7.18, MNI: 12, 17, −11; FWER p < 0.001)
- PPC encoded preferred bid value during choice (T = 3.99, MNI: −47, −48, 52)
- Frontopolar PFC distinguished market types (T = 5.05, MNI: 21, 59, 19)
- Two-way ANOVA (region × learning signal) interaction: F = 11.08, p = 0.0012

**Effect sizes:**

- r = 0.47 (DL-compliance vs. profit); r = 0.52 (MDI vs. profit); BF > 19 (DL vs. RL neural model comparison)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (competing buyers and sellers — prerecorded human opponents) [social] |
| Source content | outcome (binary accepted/rejected + profit if accepted) [non-social] |
| Target type | world (market clearing price / optimal bid level) [non-social] |
| Target content | action/policy (preferred bid value per market type) [non-social] |

## Algorithmic level

**Winning model:** DL delta rule with asymmetric leptokurtic noise (5 params: α, σₐ, σᵣ, σ₀, k)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Directional learning (DL) with delta rule updating

**Class:** Prediction error learning (action-space updating, not value-space)

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- α = 0.53 (learning rate / gain for delta rule updating of preferred bid)
- σₐ = 0.70 (Laplace distribution variance for accepted trials — above preferred bid)
- σᵣ = 0.79 (Laplace distribution variance for rejected trials — below preferred bid)
- σ₀ = 0.65 (Laplace distribution variance for other cases)
- k = 0.39 (proportion of explorative vs. exploitative trials)  (Fixed-effects fitted values reported from Table 1)

**Update rule (LLM generated):**

```text
A_{m, t+1} ← A_{m, t} + α (r − A_{m, t}), where α is a gain akin to the learning rate in RL, A_{m, t} is the preferred bid at trial t, m is the market type (SC, NC, or BC), and r is the reward (Methods 2.5.4, 'DL delta rule with Gaussian noise'; the same updating is used in the winning 2.5.6 'DL delta rule with asymmetric leptokurtic noise'); policy P_m(i) = (1/(2σ_m)) e^{−|i − A_m|/σ_m} for i > A_m after previous-trial rejection, P_m(i) = (1/(2σ_l)) e^{−|i − A_m|/σ_l} for i < A_m after previous-trial acceptance, and σ_0 for the rest of (rare) cases (Methods 2.5.5)
```

**Social term (LLM generated):**

```text
r = 10 − a (where a is the action or bid) if the bid a overbids all opponent bids and ask prices depending on the market type, and r = 0 otherwise (Methods 2.1, MDP formulation R = p(r | s, a)); the number of competing buyers (market type m) indexes the preferred bid A_m; no dedicated social parameter
```

**Social parameter(s):** None explicitly designated as social. Market type recognition is handled by maintaining separate preferred bids per market condition, not by a dedicated social parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| DL delta rule + leptokurtic jitter | Directional learning | 5 | BIC |
| DL delta rule + Gaussian jitter | Directional learning | 2 | BIC |
| Naive DL + leptokurtic jitter (nudge) | Directional learning | 4 | BIC |
| Model-based RL (counterfactual learning) + softmax | Rescorla-Wagner / counterfactual RL | 2 | BIC |
| Model-free RL (coarse bid space) + softmax | Rescorla-Wagner | 2 | BIC |
| Model-free RL + softmax | Rescorla-Wagner | 2 | BIC |
| Null model | Null | 0 | BIC |

**Comparison metric:** BIC (Bayesian Information Criterion); also Bayesian model selection (exceedance probability) for neural model comparison

**Fitting method:** group-level-fit (fixed effects, yoked parameters across all 27 subjects; also checked with individual-level fits for consistency)

**Fitted data:** choice behavior (bid selections)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — DS and pseudo-RPE from best-fitting DL algorithm used as parametric modulators in GLM

**Analysis type:** both (whole-brain at FWER p < 0.05 for DS/pseudo-RPE; ROI analysis for striatum subdivisions and PPC; exploratory whole-brain at p < 0.001 uncorrected for orthogonalized contrasts)

**Contrasts:**

- DS signal at OUTCOME (posterior putamen
- FWER p < 0.05)
- Pseudo-RPE signal at OUTCOME (NAcc/anterior putamen
- FWER p < 0.05)
- Ort-DS (DS orthogonalized w.r.t. pseudo-RPE
- posterior putamen)
- Ort-pseudo-RPE (pseudo-RPE orthogonalized w.r.t. DS
- caudate/ventral striatum, MFG, SPL)
- CHOICE_PBV (preferred bid value at choice
- left SPL)
- MARKETxBC vs MARKETxNC (bilateral SPL)
- MARKETxSC vs MARKETxNC (left SPL)
- REJECTED vs ACCEPTED modulated by MDI (right SFG/frontopolar PFC)
- ACCEPTED bid-increase modulated (dlPFC, striatum)
- REJECTED bid-increase modulated (right putamen)

**Key regions:** NAcc, putamen, dStr, striatum, vmPFC, mPFC, dlPFC, ACC

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, vmPFC, dlPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Left Putamen | −30 | −10 | 8 |
| Right Putamen | 30 | −10 | 4 |
| Left Caudate | −24 | −19 | 23 |
| Right Caudate | 24 | −10 | 26 |
| Right SPL | 45 | −43 | 60 |
| Right NAcc | 12 | 17 | −11 |
| Right Putamen | 21 | 14 | −11 |
| Right Putamen | 30 | −13 | 8 |
| Left SMG | −57 | −34 | 45 |
| Left MFG | −36 | 35 | 30 |
| Left Caudate | −27 | −7 | 26 |
| Right Caudate | 24 | −10 | 26 |
| Left MFG | −24 | 20 | 63 |
| Left SPL | −21 | −46 | 45 |
| Left SPL | −47 | −48 | 52 |
| Left SPL | −33 | −46 | 48 |
| Right SPL | 36 | −46 | 60 |
| Right SFG (frontopolar) | 21 | 59 | 19 |
| Right Putamen | 18 | 8 | −11 |
| Right Caudate | 18 | 5 | 19 |
| Left MFG | −30 | 41 | 34 |
| Right Putamen | 24 | 14 | −3 |

## Study methodology, limitations and future directions

**Study design:** experiment (market/social-competition type (no competition, buyer competition, seller competition; number of competitors))

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults

**Sample size:** N = 27 (9 male, 2 left-handed; after excluding 2 of 29 for excessive head motion); ages not reported

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (Directional-learning vs reinforcement-learning models were compared to characterize bidding; DL fit best and yielded higher payoffs, and neural signals distinguished competition conditions, but model parameters were fit to pooled data rather than used as a per-condition outcome.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Used prerecorded opponent data which may not allow disentangling market-based prior strategies from feedback-based learning
- studies using live opponents eschew this limitation but cannot control for variability induced by repeated mutual feedback
- further studies needed to verify role of feedback-based learning in double auctions.

**Future directions (from the paper):**

- Although these learning signals are difficult to decorrelate, a follow-up study could clarify their relationship, in particular, whether these signals could be partially ancillary to bidding behavior and be part of a hybrid DL-RPE architecture.
- Further studies are needed to verify the role of feedback-based learning in double auctions.
- Although studies using live opponents eschew this limitation, they cannot control well for variability induced by repeated mutual feedback, which was necessary in our study to control the bid variability in each market type.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: none |
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- social_param: MEDIUM — no explicit social parameter; market type separation is structural, not parameterized as social
- eligibility_flag: MEDIUM — social context is present (competition with other humans) but learning target is non-social
- model_mb_mf: MEDIUM — DL is described as model-based (requires prior knowledge of action space structure) but is not MB in the standard MB/MF RL sense
- sample_size (ages): LOW — participant ages not reported in accessible text
- Table 1 parameters: MEDIUM — table text was garbled/reversed; parameter values extracted from readable portions

---

Study ID `ae1da3ab45c809053_s1` · [Open this study on the review website](../index.html#paper/martinezsaito2019a)
