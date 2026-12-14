# Zhou et al. (2024), Study 4 of 4

**The social transmission of empathy relies on observational reinforcement learning**

Zhou, Y., Han, S., Kang, P., Tobler, P. N., & Hein, G. (2024). The social transmission of empathy relies on observational reinforcement learning. *Proceedings of the National Academy of Sciences*, *121*(9), e2313073121. https://doi.org/10.1073/pnas.2313073121

2024 · peer-reviewed journal · [DOI: 10.1073/pnas.2313073121](https://doi.org/10.1073/pnas.2313073121) · [code/repository](https://osf.io/n49y3/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](zhou2024a.md) · [Study 2](zhou2024b.md) · [Study 3](zhou2024c.md) · Study 4

Tags: code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Empathy still shifts toward the observed model when no prediction is requested, so the updating does not depend on an instructed prediction task. This suggests that expectations about others' emotional responses are formed and revised spontaneously during observation.

**Research question (LLM generated):** Whether the transmission of empathy depends on participants being asked to predict what the other person will express.

**Study focus (LLM generated):** social transmission of empathy without an explicit prediction requirement (ruling out implicit instruction)

**Task description:** The procedure matched Studies 1 and 3 with human demonstrators, except that the prediction screen was replaced by a blank screen so participants were never asked to predict the demonstrator's rating. They simply observed the demonstrator's empathy rating for each video and then rated their own feelings about the same recipient.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (demonstrator); observed empathy ratings of demonstrator watching pain recipient |
| Target (learns about) | Other (pain recipient); own empathic response to others' pain |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | W1_pos, W1_neg, W2_pos, W2_neg, γ |
| θ, social parameter | W1_pos |
| Y, fit to | self-report ratings (empathy ratings on 0-100 scale) |

## Computational level

**Players:** Single agent (participant), multi-target (2 demonstrators [confederates]; 4 pain recipients across sessions)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Affective, moral and prosocial learning; Empathy and vicarious experience

**Agent goal:**

- Prediction: Implicitly anticipating the demonstrator's empathy rating: no prediction response was collected (the prediction screen was replaced by a blank screen), but observational prediction errors between expected and observed demonstrator ratings were still estimated from the Rescorla-Wagner model and predicted trial-wise rating change.
- Evaluation: Evaluating and updating the participant's own feeling about the recipient's pain after each observed demonstrator rating.

**Partner type:** human (Human demonstrators as in Studies 1 and 3, with algorithmically generated empathy ratings keyed to the participant's baseline.)

**Setting:** lab

**Stimuli:** Video clips of females receiving electrical stimulation, numerical empathy ratings (0-100 scale), lightning bolt pain cues

**Keywords:** empathy, observational learning, fMRI

### Main results and effect sizes

- Study 4 removed the requirement to predict the demonstrator's rating, ruling out an implicit-instruction account on which participants in Studies 1 and 3 gave demonstrator-like ratings because they had been told to predict them
- Empathy ratings still diverged between the high- and low-empathy groups over time (chi2(1) = 20.38), and the size of that divergence was comparable to Studies 1 and 3 (chi2(2) = 0.52, P = 0.77)
- Ratings were influenced by observational prediction errors to the same degree as in the two studies that did require prediction (chi2(2) = 0.59, P = 0.75), indicating the learning is incidental rather than a product of the task instruction

**Effect sizes:**

- chi2(1) = 20.38; chi2(2) = 0.52, P = 0.77; chi2(2) = 0.59, P = 0.75

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (demonstrator) [social] |
| Source content | action/policy (empathy ratings displayed by demonstrator) [social] |
| Target type | other (pain recipient / third party) [social] |
| Target content | state (mental state; how much empathy to feel for others' pain) [social] |

## Algorithmic level

**Winning model:** The Study-1 winning empathy-update model (SI Eq. S5, Model 3: time-discounted sum of sign-separated observational prediction errors, W1/W2 x pos/neg, gamma) fitted directly to empathy ratings, r-squared 0.24 +/- 0.20 (high) and 0.23 +/- 0.18 (low); extracted PEs predicted trial-wise rating change (chi-squared(1) = 14.09, P < 0.001) with no study x PE interaction against Studies 1 and 3 (chi-squared(2) = 0.59, P = 0.75)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate, 0 <= alpha <= 1): controls update of predictions of demonstrator ratings. High empathy mean = 0.46 (SD = 0.14); Low empathy mean = 0.47 (SD = 0.13). Prior: Beta(1.1, 1.1).
- W1_pos [S] (weight on positive PEs, 1st half, -1 to +1): High empathy mean = 0.46 (SD = 0.35); Low empathy mean = -0.18 (SD = 0.49)
- W2_pos [S] (weight on positive PEs, 2nd half, -1 to +1): High empathy mean = 0.41 (SD = 0.34); Low empathy mean = -0.03 (SD = 0.37)
- W1_neg [S] (weight on negative PEs, 1st half, -1 to +1): High empathy mean = -0.10 (SD = 0.38); Low empathy mean = 0.25 (SD = 0.39)
- W2_neg [S] (weight on negative PEs, 2nd half, -1 to +1): High empathy mean = -0.18 (SD = 0.47); Low empathy mean = 0.31 (SD = 0.36)
- gamma (discount/forgetting parameter, 0 <= gamma <= 1): exponential decay of influence of previous PEs. High empathy mean = 0.80 (SD = 0.27); Low empathy mean = 0.90 (SD = 0.14). Prior: Uniform.

**Update rule (LLM generated):**

```text
V(t+1) = V(t) + α × δ_i [1]; δ_i(t) = R(t) − V(t) [2]; Model 3: Empathy(t) = Empathy(t0) + W1_pos Σ_{j=1}^{t} γ^{t−j} δ_j^pos + W1_neg Σ_{j=1}^{t} γ^{t−j} δ_j^neg, t < 25; Empathy(t0) + W2_pos Σ_{j=1}^{t} γ^{t−j} δ_j^pos + W2_neg Σ_{j=1}^{t} γ^{t−j} δ_j^neg, t ≥ 25 [5] (SI Appendix, pp. 4–5; in Study 4, which had no prediction phase, this Study-1 winning model was fitted directly to the empathy ratings, main text 'Study 4', p. 8)
```

**Social term (LLM generated):**

```text
R(t) in δ_i(t) = R(t) − V(t) is the human demonstrator's empathy rating; the discounted sums of observational prediction errors weighted by W1/W2 (pos/neg) shift the participant's own empathy rating in Eq. [5] (SI Appendix, pp. 4–5)
```

**Social parameter(s):** W1_pos, W1_neg, W2_pos, W2_neg — weights capturing the magnitude of influence of observational prediction errors (from observing another person's empathy ratings) on the observer's own empathy ratings. Separate for positive and negative prediction errors and for first/second half of learning.

**Social parameter, fitted value:** W1_pos = 0.46 (SD = 0.35)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1 (Eq. 3) | Rescorla-Wagner + cumulative PE | 3 | LAME/BMS exceedance probability |
| Model 2 (Eq. 4) | Rescorla-Wagner + cumulative PE | 4 | LAME/BMS exceedance probability |
| Model 3 (Eq. 5) [WINNING] | Rescorla-Wagner + cumulative PE | 6 | LAME/BMS exceedance probability |
| Model 4 (Eq. 6, Imitation) | Imitation | 2 | LAME/BMS exceedance probability |

**Comparison metric:** LAME (Laplace Approximation to Model Evidence) fed into BMS (Bayesian Model Selection) with exceedance probability (XP). Winning model: XP = 1.

**Fitting method:** individual-level-fit (parameters optimized by minimizing negative log posterior probability using fmincon with multiple starting points)

**Fitted data:** self-report ratings (empathy ratings on 0-100 scale)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) / PPI

**Analysis type:** whole-brain (with SVC-FWE for specific AI analyses)

**Contrasts:**

- Parametric modulation of neural activity by trial-by-trial empathy ratings at baseline (manipulation check)
- Parametric modulation by observational prediction errors from RL model during demonstrator rating reveal
- High vs. low empathy group contrast on observational PE parametric modulator
- PPI: left TPJ seed, connectivity modulated by W1 parameter during self-rating phase (painful videos)
- W1 regressed against AI activation during self-rating phase (SVC-FWE)
- Group x session (baseline vs. generalization) interaction in left AI (SVC-FWE)

**Key regions:** Observational prediction errors encoded in dmPFC (high empathy group) and premotor/MCC/AI (low empathy group, inverse PEs). Group differences in TPJ, MCC, premotor, occipital, AI. W1 modulated left TPJ-left AI and left TPJ-vmPFC connectivity during self-rating. AI activation changed after learning (increased in high empathy, decreased in low empathy group). AI also correlated with baseline empathy ratings.

**Regions, atlas parcels of the reported peaks (LLM generated):** dmPFC, vmPFC, insula, STS

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| dmPFC | -6 | 48 | 34 |
| R premotor | 52 | 4 | 48 |
| L fusiform | -44 | -66 | -24 |
| Cerebellum | -8 | -60 | -12 |
| L premotor | -42 | 6 | 46 |
| Precuneus | 22 | -74 | 44 |
| Cerebellum | 0 | -70 | -32 |
| R Lingual | 10 | -64 | -12 |
| dMCC/SMA | 6 | 2 | 64 |
| R AI | 46 | 2 | 2 |
| Cuneus | 2 | -80 | 18 |
| dMCC | 4 | 4 | 64 |
| R Premotor | 56 | 2 | 44 |
| L AI | -52 | 8 | -12 |
| L Occipital | -46 | -78 | 18 |
| L TPJ | -56 | -58 | 20 |
| L AI (TPJ connectivity) | -38 | 4 | -10 |
| vmPFC (TPJ connectivity) | -8 | 50 | -4 |
| L AI | -36 | -2 | -6 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI / behavioral

**Population:** healthy adults (M=21)

**Sample size:** N = 55 analyzed (56 healthy Asian females recruited; 1 excluded for not finishing); 27 in the high-empathy group; mean age 20.9 +/- 2.2 y; independent of the other samples

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** [https://osf.io/n49y3/](https://osf.io/n49y3/)

**Limitations (from the paper):**

- We report findings from four independent samples that all consisted of young female participants"
- "future research should investigate observational learning of empathy in males and across the life span"
- "individual differences in intelligence and cognitive abilities should be taken into account"
- "it would be important to investigate changes in actual prosocial behavior in real life

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- learning_mode target_content: MEDIUM — the paper frames the target as "empathic response to pain" which is a complex construct combining state (emotional) and action (rating). Classified as state (mental state) but could also be classified as action/policy.
- model_mb_mf: MEDIUM — classified as MF because the RW model is a canonical model-free algorithm, but the empathy update equation is not standard RL; it's a linear accumulation model.
- ecological_validity: MEDIUM — the demonstrator ratings are algorithmically generated which is a design feature, not fully clear from methods section alone.
- Baseline empathy rating coordinates: LOW — the paper states "Whole-brain analyses across all participants revealed activations in the dMCC, bilateral AI, and the bilateral TPJ" for baseline but exact coordinates not provided in main text or supplement for this specific analysis.

---

Study ID `ac53f156a8e951830_s4` · [Open this study on the review website](../index.html#paper/zhou2024d)
