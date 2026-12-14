# Namba et al. (2024)

**Computational analysis of value learning and value-driven detection of neutral faces by young and older adults**

Namba, S., Saito, A., & Sato, W. (2024). Computational analysis of value learning and value-driven detection of neutral faces by young and older adults. *Frontiers in Psychology*, *15*, 1281857. https://doi.org/10.3389/fpsyg.2024.1281857

2024 · peer-reviewed journal · [DOI: 10.3389/fpsyg.2024.1281857](https://doi.org/10.3389/fpsyg.2024.1281857) · [code/repository](https://osf.io/rw3e4/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: code available, behavioral, Older adults or lifespan, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Older adults both updated face values more slowly and accumulated evidence more slowly when searching for those faces, while only in younger adults did the speed of learning predict the later search advantage. Value acquired through feedback appears to feed forward into perception, but the coupling between the two stages weakens with age.

**Research question (LLM generated):** Whether learned monetary value attached to faces changes how efficiently those faces are later detected, and whether this link differs between younger and older adults.

**Study focus (LLM generated):** Associative value learning and value-driven detection of neutral faces (re-analysis of Saito et al. 2022a, b behavioral data); age-related differences in feedback sensitivity and visual search efficiency

**Task description:** Participants chose one face from a pair of neutral faces to maximize earnings across 300 trials, receiving probabilistic monetary reward (+20 yen), punishment (−20 yen), or zero feedback. Subsequently, in a visual search task (192 trials), participants detected whether one face differed from three distractors, where targets were the previously learned value-associated faces.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; monetary reward/punishment feedback on chosen face |
| Target (learns about) | Other (neutral face stimuli); emotional value associated with faces |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | η_r, η_p, τ_r, τ_p (learning task); DDM for the search task: α, ν, t0 with z fixed |
| θ, social parameter | η_p |
| Y, fit to | Choice behavior (associative learning task); response times and accuracy (visual search task) |

## Computational level

**Players:** Single agent (participant), multi-target (6 neutral face stimuli in 3 pairs)

**Agent constellation:** Individual (Single learner chooses between paired neutral-face stimuli for reward/punishment/zero outcomes, then completes a visual search task; no live social partner or target is present in either task despite the use of face stimuli.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Social stimuli as reinforcers [medium confidence]

**Agent goal:**

- Prediction: Predicting whether choosing a given neutral face will yield +20 yen, -20 yen, or 0 yen, generating the prediction error term in the reinforcement learning model.
- Evaluation: Assigning an acquired reward or punishment value to each of the six neutral faces, which then modulates how quickly that face is detected in the later visual search task.
- Action / policy: Choosing one face from each presented pair on each of 300 betting trials.

**Partner type:** none (No social counterpart; face photographs served only as visual stimuli in a betting game and a visual search display.)

**Setting:** lab

**Stimuli:** Grayscale neutral male face photographs, monetary feedback (reward/punishment/zero)

**Keywords:** facial expression detection, associative learning, diffusion model, emotional value, gerontology

### Main results and effect sizes

- Younger participants had higher learning rates than older participants for both reward (group difference = 0.04, 95% CI [0.02, 0.07]) and punishment (group difference = 0.10, 95% CI [0.04, 0.16])
- Younger participants showed higher drift rates (v) than older participants across all conditions (v_reward group diff = 0.35, 95% CI [0.05, 0.66]; v_punishment group diff = 0.49, 95% CI [0.24, 0.74]; v_zero group diff = 0.32, 95% CI [0.08, 0.57])
- Shorter non-decision time (t0) in younger vs. older participants (group diff = −0.15, 95% CI [−0.16, −0.13])
- In younger participants only, reward learning rate correlated with drift rate for reward-associated faces (Spearman's r = 0.38, p = 0.04)
- No cross-model correlations in older participants (|r|s < 0.32, ps > 0.10)
- Main effect of learning condition on associative learning (F(2, 110) = 49.61, p < .001, η²_G = 0.32)
- Age × learning condition interaction (F(7, 43) = 7.43, p = 0.001, η²_G = 0.07)

**Effect sizes:**

- 95% Bayesian credible intervals reported for all model parameters (see main_result above); η²_G = 0.32 for learning condition main effect; η²_G = 0.07 for age × learning condition interaction; Spearman's r = 0.38 for reward learning rate–drift rate correlation in younger adults.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary reward/punishment feedback) [non-social] |
| Target type | other (neutral face stimuli representing other individuals) [social] |
| Target content | stimulus (emotional value associated with neutral faces) [social] |

## Algorithmic level

**Winning model:** Two models applied to separate tasks: 1. Rescorla-Wagner with separate learning rates and inverse temperatures for reward and punishment (η_r, η_p, τ_r, τ_p) — applied to associative learning task 2. Hierarchical Drift Diffusion Model (α, ν, t0; z fixed at 0.5) — applied to visual search task

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Drift-diffusion

**Class:** Prediction error learning (associative learning); Evidence accumulation / decision process (visual search)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- η_r (learning rate for reward) [S — learning about socially-valued faces]: Younger mean = 0.05 [0.03, 0.08]; Older mean = 0.01 [0.00, 0.02]
- η_p (learning rate for punishment) [S]: Younger mean = 0.12 [0.07, 0.19]; Older mean = 0.02 [0.01, 0.05]
- τ_r (inverse temperature for reward): Younger mean = 7.98 [6.71, 9.65]; Older mean = 11.70 [7.98, 16.70]
- τ_p (inverse temperature for punishment): Younger mean = 4.50 [3.66, 5.46]; Older mean = 3.95 [3.09, 4.89]
- α (threshold separation): Condition-specific, group-level (no single fitted value reported per individual)
- ν (drift rate): Condition-specific, group-level
- t0 (non-decision time): Younger mean = 0.36 [0.35, 0.36]; Older mean = 0.50 [0.49, 0.52]

**Update rule (LLM generated):**

```text
Methods 2.4.1 'Associative learning task' (p. 5): 'we calculated prediction error (PE) by subtracting the monetary outcome (+1, 0, −1) from the expected value (EV) for each choice. After that, the following updating rule was formulated.' EV_new = EV_old + η_r × PE for reward; EV_new = EV_old + η_p × PE for punishment; softmax choice with inverse temperatures τ_r, τ_p
```

**Social parameter(s):** η_r and η_p — learning rates for reward and punishment feedback about the emotional value of neutral faces; these capture sensitivity to social-value-relevant feedback.

**Social parameter, fitted value:** η_p = 0.12 (range 0.07–0.19)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RW with separate reward/punishment parameters | Rescorla-Wagner | 4 | posterior predictive check |
| Hierarchical DDM | Drift-Diffusion Model | 3 | posterior predictive check |

**Comparison metric:** Posterior predictive check (no formal model comparison — only one model per task)

**Fitting method:** Individual-level fit via Bayesian hierarchical modeling (MCMC with 4 chains, 5000 iterations, 5000 burn-in; R-hat = 1.0)

**Fitted data:** Choice behavior (associative learning task); response times and accuracy (visual search task)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychology

**Method:** Behavioral

**Population:** mixed (M=22.6)

**Sample size:** N = 61 (29 younger adults, mean age 22.6 ± 2.1 years, 13 women; 32 older adults, mean age 73.5 ± 5.3 years, 16 women)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (RL and drift-diffusion parameters were compared between young and older adults; younger adults had higher learning rates, higher drift rate nu and shorter t0, and the reward learning rate correlated with drift rate nu only in younger adults.)

**Code / repository:** [https://osf.io/rw3e4/](https://osf.io/rw3e4/)

**Limitations (from the paper):**

- Number of younger participants with successful learning outcomes was greater than that of older participants
- 80:20 feedback ratio may have been too easy for younger adults and too difficult for older adults
- poor fit of RL model for older adults who failed to learn
- factors other than age (e.g., IQ) may contribute to observed differences
- only young male neutral faces used as stimuli which may bias results
- constrained number of trials (32) for diffusion model raises concerns about stable parameter estimates.

**Future directions (from the paper):**

- Thus, further research using a visual search task with more appropriate connections to associative learning tasks needs to be designed.
- By directly applying the combined [drift diffusion and reinforcement learning] model to one learning task, we can expect to gain insight into the relationships between the mathematical parameters.
- We expect our findings to provide insights into the neural mechanisms for value-driven detection of neutral faces and their aging patterns, which should be investigated in future computational neuroimaging studies.
- Further research is warranted to test the task of value-driven detection of neutral faces and its computational modeling for clinical populations.
- Future research endeavors may demand the use of more trials and larger sample sizes to enhance the depth and scope of inquiry.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `eligibility_flag`: MEDIUM — borderline social context; faces are stimuli not social agents
- `model_params` (DDM α, ν condition-specific values): MEDIUM — posterior distributions shown in figures but exact numerical means per condition not all tabulated
- `wc_guidelines` Rule 8 (posterior predictive check): LOW — referenced in supplement figures which could not be fully accessed
- Prior distributions for both models: cannot verify — described as in supplement which failed extraction

---

Study ID `a35d4c61245866a1e_s1` · [Open this study on the review website](../index.html#paper/namba2024a)
