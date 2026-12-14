# Cavanagh et al. (2011)

**Social stress reactivity alters reward and punishment learning**

Cavanagh, J. F., Frank, M. J., & Allen, J. J. B. (2011). Social stress reactivity alters reward and punishment learning. *Social Cognitive and Affective Neuroscience*, *6*(3), 311–320. https://doi.org/10.1093/scan/nsq041

2011 · peer-reviewed journal · [DOI: 10.1093/scan/nsq041](https://doi.org/10.1093/scan/nsq041)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: EEG · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Social stress does not degrade learning uniformly. It shifts the balance between learning from good and from bad outcomes, and in opposite directions depending on how punishment-sensitive the person is, with more sensitive individuals becoming more attuned to negative feedback under observation. Accompanying changes in mediofrontal theta tie the effect to altered feedback processing driven by affective reactivity rather than to a general drop in performance.

**Research question (LLM generated):** Whether being watched and evaluated by others changes how people learn from rewards versus punishments, and whether that change depends on trait sensitivity to punishment.

**Study focus (LLM generated):** Learning under social stress; how trait punishment sensitivity and state negative affect during social evaluative threat alter reward and punishment reinforcement learning

**Task description:** Participants performed a probabilistic reinforcement learning task (training with feedback, then test without feedback) using abstract stimulus pairs with different reward probabilities (80/20, 70/30, 60/40). A social evaluative threat manipulation (video camera, experimenter observation, performance pressure) was introduced between benign (T1) and stress (T2) conditions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; probabilistic binary correctness feedback on chosen stimulus |
| Target (learns about) | World; stimulus-action values (which abstract stimulus to approach/avoid) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_G, alpha_L (fit-to-train gain/loss learning rates), α'_G, α'_L (fit-to-test gain/loss learning rates), β (gain/temperature) |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), no social interaction partner. Social evaluative threat provided by experimenters observing performance.

**Agent constellation:** Individual [medium confidence] (Two experimenters directly watch and verbally pressure the participant during the stress (T2) condition as a social-evaluative-threat manipulation (video camera, standardized pressuring prompts), but they never participate in or give feedback within the probabilistic learning task itself. The learning task (choosing among stimulus pairs for probabilistic reward/punishment) is single-agent throughout, with no live demonstrator or interactive partner.)

**Topic (LLM generated):** Modulators and contexts of learning; Stress and threat inductions; Social presence and audience

**Agent goal:**

- Prediction: Predicting whether choosing a given abstract stimulus will yield 'Correct' or 'Incorrect' feedback under 80/20, 70/30 and 60/40 contingencies.
- Evaluation: Computing action values that support approaching the most rewarded and avoiding the most punished stimuli in the no-feedback test phase.

**Partner type:** none (No learning partner; the social element is the observing male experimenter and female assistant plus video camera used to create social-evaluative threat.)

**Setting:** lab

**Stimuli:** Abstract visual stimuli (Japanese Hiragana characters), binary feedback ("Correct"/"Incorrect")

**Keywords:** social evaluative threat, computational psychiatry, reinforcement learning, anterior cingulate, EEG

### Main results and effect sizes

- Main Results:
- Trait punishment sensitivity (BIS) x stress interaction on high-conflict accuracy change (F(1,36) = 4.06, η² not reported)
- BIS group x stress interaction on fit-to-test learning rates (F(1,36) = 4.72)
- Low BIS: stress shifted toward better reward learning, poorer punishment learning
- High BIS: opposite pattern (better punishment learning under stress)
- Negative affect x BIS group interaction on high-conflict NoGo accuracy (F(1,41) = 6.02)
- Negative affect correlated with response-locked theta power (r(45) = 0.32)
- Heart rate reactivity correlated with negative affect in High BIS group only (r(20) = 0.61 vs r(27) = -0.13; Fisher's z = 2.63)
- BIS group differences in brain-behavior relationship: feedback theta predicted punishment learning in Low BIS (β = 0.06); response x feedback theta interaction predicted punishment learning in High BIS (β = 0.21)

**Effect sizes:**

- F(1,36) = 4.06 (BIS x valence on accuracy change); F(1,36) = 4.72 (BIS x valence on learning rates); F(1,41) = 6.02 (BIS x negative affect on NoGo accuracy); r = 0.61 (HR-negative affect, High BIS); r = 0.32 (negative affect - response theta); β = 0.26 (BIS x negative affect on HR reactivity); β = 0.20 (three-way theta interaction on NoGo accuracy)

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome [non-social] |
| Target type | world [non-social] |
| Target content | stimulus / action/policy [non-social] |

## Algorithmic level

**Winning model:** Q-learning with separate gain/loss learning rates (αG, αL, β); parallel model for fit-to-train (PFC) and fit-to-test (striatal) learning rates  Formula (from supplement): - Qi(t+1) = Qi(t) + αG[R(t) − Qi(t)]+ + αL[R(t) − Qi(t)]− - Parallel test model: Q'i(t+1) = Q'i(t) + α'G[R(t) − Q'i(t)]+ + α'L[R(t) − Q'i(t)]− - Softmax: Pi(t) = exp(Qi(t)/β) / Σj exp(Qj(t)/β)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- αG: learning rate for gains (fit-to-train). Mean T1: 0.29 (SD 0.31); T2: 0.31 (SD 0.30)
- αL: learning rate for losses (fit-to-train). Mean T1: 0.16 (SD 0.22); T2: 0.14 (SD 0.24)
- α'G: learning rate for gains (fit-to-test). Mean T1: 0.43 (SD 0.40); T2: 0.44 (SD 0.36)
- α'L: learning rate for losses (fit-to-test). Mean T1: 0.30 (SD 0.38); T2: 0.27 (SD 0.32)
- β: inverse gain / exploration-exploitation parameter (value not reported)

**Update rule (LLM generated):**

```text
Q_i(t+1) = Q_i(t) + α_G [R(t) – Q_i(t)]+ + α_L [R(t) – Q_i(t)]−; P_i(t) = exp(Q_i(t) / β) / Σ_j exp(Q_j(t) / β); parallel test model: Q'_i(t+1) = Q'_i(t) + α'_G [R(t) – Q'_i(t)]+ + α'_L [R(t) – Q'_i(t)]− (Supplementary Data .doc, 'Reinforcement learning model' section, p. 1; R = 1 for Correct, R = 0 for Incorrect)
```

**Social term (LLM generated):**

```text
No social term: the model is fitted to probabilistic selection task choices, and social stress (the Trier Social Stress Test between T1 and T2) is an experimental context whose effect is tested on the fitted learning rates, not a model variable (main text, Methods 'Reinforcement learning model', p. 313)
```

**Social parameter(s):** None. No parameters in the model are explicitly social. The social manipulation (stress) is an experimental context variable, not a model parameter.

### Model comparison

- [{"name": "Q-learning with separate gain/loss learning rates (dual: fit-to-train + fit-to-test)", "family": "Q-learning", "n_params": 5, "metric": "Pseudo-R²"}]
- Note: Only one model was tested
- no model comparison was performed.

**Comparison metric:** Pseudo-R² (no formal model comparison; single model)

**Fitting method:** individual-level-fit (simplex method / fmincon maximizing log likelihood per subject)

**Fitted data:** choice behavior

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none (EEG study, not fMRI)

**Analysis type:** N/A (EEG, not neuroimaging)

**Contrasts:**

- Response-locked theta power (3–9 Hz, 0–100 ms post-response) at FCz
- Feedback-locked theta power (3–9 Hz, 250–450 ms post-feedback) at FCz
- Incorrect − Correct feedback theta difference

**Key regions:** mPFC, ACC

### Peak coordinates (MNI)

N/A — EEG study; scalp electrode FCz used as primary site; no MNI coordinates applicable.

## Study methodology, limitations and future directions

**Study design:** experiment (social-evaluative threat / stress induction (benign T1 vs. stress T2, with camera and monitoring))

**Field of study:** Neuroscience

**Method:** EEG / behavioral

**Population:** healthy adults (M=18.9)

**Sample size:** N = 50 (26 females); mean age 18.9 years (SD = 1). After exclusions: N = 42 for T1 analyses, N = 45 for T2 analyses, N = 38 for joint T1/T2 analyses.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (Stress-related change (T2–T1) in gain/loss learning rates depended on trait punishment sensitivity (Low vs. High BIS group) and state negative affect.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Manipulations of stress controllability are difficult to manage with human participants, especially when the task requires veritable interaction"
- "we regretfully did not measure an appraisal of perceived controllability"
- "some aspects of hypothesized striatal and dopaminergic functions remain difficult or impossible to assess with human neuroimaging

**Future directions (from the paper):**

- Future investigations could gather appraisals of stress controllability as well as manipulate the veracity or intensity of task feedback.
- Some aspects of hypothesized striatal and dopaminergic functions remain difficult or impossible to assess with human neuroimaging. Social, cognitive and behavioral neuroscientists should continue to strive toward hypotheses that are able to be cross-validated and translated between methodologies and species.
- Dysfunctional stress reactivity may be a risk factor for prolonged affective distress, yet mechanisms underlying this process remain under-explained.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- eligibility_flag: MEDIUM — borderline social learning; social context is stress manipulation only
- social_param: HIGH — confirmed no social parameters in the model
- β parameter value: LOW — inverse gain parameter value not reported in text or supplement
- effect_size: MEDIUM — F-statistics reported but η² or Cohen's d not provided for most effects
- model_mb_mf: HIGH — clearly model-free Q-learning

## Task figure

![Task figure](../task_figures/ac739eb9ee61d9c5a.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ac739eb9ee61d9c5a_s1` · [Open this study on the review website](../index.html#paper/cavanagh2011a)
