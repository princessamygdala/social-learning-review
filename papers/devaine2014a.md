# Devaine et al. (2014)

**The social Bayesian brain: Does mentalizing make a difference when we learn?**

Devaine, M., Hollard, G., & Daunizeau, J. (2014). The social Bayesian brain: Does mentalizing make a difference when we learn? *PLoS Computational Biology*, *10*(12), e1003992. doi:10.1371/journal.pcbi.1003992

2014 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1003992](https://doi.org/10.1371/journal.pcbi.1003992)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Framing alone decided whether participants recruited recursive reasoning about the opponent's mind: told they faced a person, they behaved like mentalizers and came out ahead, whereas the same contingencies framed as a gambling device elicited simple win-stay heuristics and losses. Mentalizing is deployed on the basis of beliefs about who one is dealing with rather than on the statistics of the environment.

**Research question (LLM generated):** Whether believing that an opponent is a person changes how people learn, when the feedback they receive is identical either way.

**Study focus (LLM generated):** Mentalizing learning; recursive theory-of-mind belief updating during a repeated competitive hide-and-seek game against artificial agents of varying ToM depth, comparing a social framing (human opponent) with a matched non-social framing (casino slot machine)

**Task description:** Participants played a repeated competitive "hide and seek" game (60 trials per game) against four artificial agents of varying Theory of Mind sophistication (random biased, 0-ToM, 1-ToM, 2-ToM), choosing between two options and receiving correct/incorrect feedback. The task was framed either as playing against other human players (social framing) or as a casino gambling task (non-social framing), with identical feedback structure in both conditions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (opponent); opponent's binary choices (actions) across trials |
| Target (learns about) | Other (opponent); opponent's next action / opponent's beliefs about one's own strategy (recursive mental states) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | σ_k (prior volatility of opponent's log-odds), β (behavioral temperature), bias (session-specific) |
| θ, social parameter | - σₖ [S] |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (4 artificial opponents of varying ToM sophistication; 2x4 factorial design across framings and opponents)

**Agent constellation:** Dyadic-interactive (Repeated two-player 'hide and seek' game against a single artificial k-ToM opponent at a time (one of 4 sophistication levels, 60 trials per game), with the opponent's choices generated live in response to the participant's history via Bayesian updating; opponent is an automated/artificial agent (relevant to eligibility flagging elsewhere) but the interaction topology is a live two-party exchange, so Dyadic-interactive.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Strategic and recursive reasoning; Belief and knowledge inference; Competition

**Agent goal:**

- Prediction: Predicting the opponent's next binary choice (which hiding place / which slot machine) on each of 60 trials per session.
- Inference: Inferring the opponent's hidden states, including their sophistication level k and their beliefs about the participant's own strategy.
- Action / policy: Choosing between the two options each trial via a softmax over expected payoff given the predicted opponent action.
- Simulation / planning: Recursively simulating the opponent as a Bayesian learner who is itself modeling the participant ('I think that you think that I think'), which is what the k-ToM update rule implements.

**Partner type:** artificial (All opponents were artificial algorithms (random-biased, 0-ToM, 1-ToM, 2-ToM), although under the social framing participants were led to believe they were playing against the other people in the room.)

**Setting:** lab

**Stimuli:** Binary choice options (hiding places or slot machines), correct/incorrect feedback

### Main results and effect sizes

- Main Results:
- Participants significantly won in the social framing (mean cumulative earnings u̅₆₀ = 1.79, p = 0.008) but significantly lost in the non-social framing (u̅₆₀ = −1.28, p = 0.047)
- Social framing effect on cumulative earnings difference: u̅₆₀ = 3.07, p = 0.002
- Main effect of framing on final earnings (F = 7.49, p = 0.007)
- Performance significantly decreased with opponent sophistication (F = 6.96, p = 0.009)
- No framing × opponent interaction (F = 0.89, p = 0.35)
- Strongest framing effect against 1-ToM opponent (t = 2.9, p = 0.003)
- No framing effect in control (RB) condition (t = 0.1, p = 0.43)
- Volterra weights: social framing decreased imitation of opponent (v₁ᵒᵖ: F = 6.6, p = 0.01) and own-action perseveration (v₁ˢᵉˡᶠ: F = 13.7, p = 0.0003)
- Optimality (similarity to "best k-ToM response") significantly correlated with final earnings (r = 0.25, p = 0.0001)
- Optimality increased in social framing (F = 5.62, p = 0.02) and decreased with opponent sophistication (F = 18.5, p = 0.0001)
- RFX-BMS: T+ (ToM) family exceedance probability = 100% in social framing; T− (no-ToM) EP = 96% in non-social framing
- T+B+ (ToM + Bayesian) subfamily EP = 98% in social framing; T−B− EP = 99% in non-social framing
- 2-ToM most prevalent model in social framing; WSLS most likely in non-social framing

**Effect sizes:**

- Main Results:
- Participants significantly won in the social framing (mean cumulative earnings u̅₆₀ = 1.79, p = 0.008) but significantly lost in the non-social framing (u̅₆₀ = −1.28, p = 0.047)
- Social framing effect on cumulative earnings difference: u̅₆₀ = 3.07, p = 0.002
- Main effect of framing on final earnings (F = 7.49, p = 0.007)
- Performance significantly decreased with opponent sophistication (F = 6.96, p = 0.009)
- No framing × opponent interaction (F = 0.89, p = 0.35)
- Strongest framing effect against 1-ToM opponent (t = 2.9, p = 0.003)
- No framing effect in control (RB) condition (t = 0.1, p = 0.43)
- Volterra weights: social framing decreased imitation of opponent (v₁ᵒᵖ: F = 6.6, p = 0.01) and own-action perseveration (v₁ˢᵉˡᶠ: F = 13.7, p = 0.0003)
- Optimality (similarity to "best k-ToM response") significantly correlated with final earnings (r = 0.25, p = 0.0001)
- Optimality increased in social framing (F = 5.62, p = 0.02) and decreased with opponent sophistication (F = 18.5, p = 0.0001)
- RFX-BMS: T+ (ToM) family exceedance probability = 100% in social framing; T− (no-ToM) EP = 96% in non-social framing
- T+B+ (ToM + Bayesian) subfamily EP = 98% in social framing; T−B− EP = 99% in non-social framing
- 2-ToM most prevalent model in social framing; WSLS most likely in non-social framing

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (opponent / artificial agent) [social] |
| Source content | action/policy (opponent's binary choices across trials) [social] |
| Target type | other (opponent) [social] |
| Target content | state (mental state; beliefs about one's own next move — recursive beliefs) [social] |

## Algorithmic level

**Winning model:** k-ToM (2-ToM most prevalent in social framing); meta-Bayesian recursive belief updating (σₖ prior volatility, β exploration temperature, bias term; 3 free parameters). In non-social framing: WSLS (or possibly Bayesian sequence learning; 2 parameters).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Recursive mentalizing / belief updating (social framing); heuristic strategy (non-social framing)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- σₖ: prior volatility of opponent's log-odds (controls learning rate) — parameter for k-ToM level k [S]
- β: exploration/behavioral temperature (softmax inverse temperature)
- bias: session-specific bias toward one option
- For k-ToM (k ≥ 1): hidden states xᵏ lump opponent's volatility and temperature; updated via meta-Bayesian scheme
- lᵏₜ, ₖ: posterior probability that opponent is k-ToM [S] (learned, not a free parameter)
- No mean fitted values reported for individual parameters.

**Update rule (LLM generated):**

$$
0-ToM
$$

**Social term (LLM generated):**

```text
1-ToM mapping (Eq. 4, p. 3): P(a^{op}_t = 1) = s∘v^1(x^1_t); v^1(x^1_t) = (p^{self}_t ΔU^1_t + (1 − p^{self}_t) ΔU^0_t)/β_t; p^{self}_t = s(μ^0_{t−1} / √(1 + (Σ^0_{t−1} + σ^0) 3/π²)), where ΔU^i_t = U(a^{op} = 1, a^{self} = i) − U(a^{op} = 0, a^{self} = i); and the sophistication posterior λ^{k, κ}_t in Eq. 5 (the belief that the opponent is κ-ToM)
```

**Social parameter(s):** - σₖ [S]: prior volatility controlling how quickly the agent updates beliefs about the opponent's strategy; the recursive depth k itself is the key "social" feature — it indexes the depth of mentalizing (recursive beliefs about other's beliefs) - lᵏₜ, ₖ [S]: learned posterior probability over opponent's ToM sophistication level

**Social parameter, fitted value:** - σₖ [S]

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| 0-ToM | Bayesian belief updating | 3 | Free energy (variational Laplace) → RFX-BMS exceedance probability |
| 1-ToM | Meta-Bayesian (recursive) | 3 | Free energy → RFX-BMS EP |
| 2-ToM | Meta-Bayesian (recursive) | 3 | Free energy → RFX-BMS EP |
| 3-ToM | Meta-Bayesian (recursive) | 3 | Free energy → RFX-BMS EP |
| hBL (hierarchical Bayesian Learner) | Hierarchical Bayesian | 5 | Free energy → RFX-BMS EP |
| 1-BSL | Bayesian sequence learning | 3 | Free energy → RFX-BMS EP |
| 2-BSL | Bayesian sequence learning | 3 | Free energy → RFX-BMS EP |
| 3-BSL | Bayesian sequence learning | 3 | Free energy → RFX-BMS EP |
| 1-Inf | Influence learning (non-Bayesian ToM) | 3 | Free energy → RFX-BMS EP |
| 2-Inf | Influence learning (non-Bayesian ToM) | 4 | Free energy → RFX-BMS EP |
| RL | Rescorla-Wagner | 3 | Free energy → RFX-BMS EP |
| WSLS | Heuristic (win-stay/lose-switch) | 2 | Free energy → RFX-BMS EP |
| Nash | Game-theoretic equilibrium | 1 | Free energy → RFX-BMS EP |
| Volterra decomposition | Non-parametric (reference model) | 17 | Free energy → RFX-BMS EP |

**Comparison metric:** Variational free energy (approximation to log model evidence under Laplace approximation) → Random-effects Bayesian Model Selection (RFX-BMS) with exceedance probabilities; family-level inference (T+/T−, B+/B− partitions); between-condition RFX-BMS for stability assessment; confusion matrix from Monte-Carlo simulations for model identifiability

**Fitting method:** individual-level-fit (variational Bayesian inversion per participant per condition using VBA toolbox; 14 models × 26 participants × 2 framings × 4 opponents = 2912 model inversions)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (task framing (social 'hide-and-seek' vs non-social casino gambling) and opponent type/ToM sophistication (random-biased, 0-ToM, 1-ToM, 2-ToM))

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults (M=22.5)

**Sample size:** N = 29 recruited (15 female, mean age = 22.5, SD = 3.8); 3 excluded for low 3-back performance; N = 26 analyzed

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (Bayesian model comparison characterized participants' learning strategy: choice sequences were best explained by sophisticated recursive k-ToM (mentalizing) models only in the social framing and by non-mentalizing models in the non-social framing, matching higher performance against ToM opponents in the social frame.)

**Code / repository:** not reported

**Limitations (from the paper):**

- order effect" — social framing always preceded non-social, which could introduce training, priming, or cognitive fatigue effects
- potential motivational/attentional confounds from social vs. non-social framing
- potential confound from difference in understanding of task structure between framings
- model confusion between WSLS and Bayesian sequence learning in non-social condition
- k-ToM model does not capture mentalizing from low-level social signals (eye gaze, facial expression, body posture)
- unclear how results generalize to contexts with different incentives for mentalizing
- effort cost of mentalizing in complex settings might overcome expected gains

**Future directions (from the paper):**

- our current (imbalanced) design could detect a net performance decline from the social to the non-social condition... We will address this potential design imbalance in forthcoming experiments.
- it would still require some modification to capture the difference between people who pass and people who fail the false belief test... We will pursue this in subsequent publications.
- one could assess its developmental aspect by quantifying the drift in ToM sophistication that occurs when we age.
- our approach could be adapted to perform ethological inter-species comparisons of ToM sophistication (e.g. monkeys, great apes and humans).
- one may wish to quantify pathological impairments of mentalizing in neuropsychiatric disorders such as autism or schizophrenia. We are currently pursuing these ideas.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM — mean fitted parameter values not reported for individual parameters (σₖ, β); only model frequencies and exceedance probabilities reported
- effect_size: MEDIUM — effect sizes reported as F-statistics, t-values, r-values, and p-values; no standardized effect sizes (Cohen's d, η²) explicitly reported
- wc_guidelines rule 8: MEDIUM — model validation is partial (fit accuracy and qualitative fit shown, but no formal posterior predictive check)

---

Study ID `ae41a6609b6740e29_s1` · [Open this study on the review website](../index.html#paper/devaine2014a)
