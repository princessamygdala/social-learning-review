# Topel et al. (2024)

**Adapting to uncertainty: The role of anxiety and fear of negative evaluation in learning in social and non-social contexts**

Topel, S., Ma, I., van Duijvenvoorde, A. C. K., van Steenbergen, H., & de Bruijn, E. R. A. (2024). Adapting to uncertainty: The role of anxiety and fear of negative evaluation in learning in social and non-social contexts. *Journal of Affective Disorders, 363*, 310--319. https://doi.org/10.1016/j.jad.2024.07.066

2024 · peer-reviewed journal · [DOI: 10.1016/j.jad.2024.07.066](https://doi.org/10.1016/j.jad.2024.07.066) · [code/repository](https://osf.io/62mc7/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People updated faster from outcomes attributed to another person than from matched non-social outcomes, and this was related to fear of negative evaluation rather than to general trait anxiety. Concern about how one is judged, not anxiety broadly, is what makes social feedback carry extra weight. Learning rates did not track the stable-versus-volatile manipulation as expected, which weakens the volatility part of the design.

**Research question (LLM generated):** Whether learning under uncertainty differs when outcomes come from another person rather than a machine, and whether trait anxiety or fear of negative evaluation accounts for any difference.

**Study focus (LLM generated):** Learning under uncertainty in social vs. non-social contexts; role of trait anxiety and fear of negative evaluation (FNE) in reinforcement learning with stable/volatile outcome contingencies.

**Task description:** In a modified trust game (social task), participants as "deciders" chose which of two online "responders" to share points with on each trial; the responder either reciprocated (no loss) or kept all points (loss), with loss probabilities either stable (75/25%) or volatile (80/20% reversing every 15 trials). A matched non-social control task replaced players with slot machines.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other's reciprocation outcomes (social: loss/no-loss from player decisions); world (non-social: loss/no-loss from slot machines) |
| Target (learns about) | Other's loss probability / trustworthiness (social); world's loss probability (non-social) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_social_stable, α_social_volatile, α_nonsocial_stable, α_nonsocial_volatile, β, φ |
| θ, social parameter | alpha_social_stable |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (2 fictitious online players per block in social task; 2 slot machines in non-social task)

**Agent constellation:** Dyadic-interactive [medium confidence] (Modified trust game with two simultaneously present fictitious online 'responders' that the participant chooses between on every trial (a socially framed two-armed bandit); the chosen responder reciprocates or not per a fixed stable/volatile probability schedule. Judgment call: the per-trial exchange with whichever responder is chosen resembles a Dyadic-interactive exchange, but because two partners are concurrently available as choice options across the whole task (rather than a single sustained one-partner relationship), this was coded as Group. The matched non-social slot-machine control condition was not scored.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Modulators and contexts of learning; Uncertainty and change; Trust and trustworthiness; Reciprocity; Uncertainty and change

**Agent goal:**

- Prediction: Predicting the probability that each responder (or slot machine) will result in a loss of the shared points on the next trial, updated by probability prediction errors.
- Action / policy: Choosing which of the two responders (or slot machines) to share points with on each trial, combining learned loss probability with the trial-specific point magnitude in a softmax.

**Partner type:** artificial (Participants were told they were matched in real time with other online players and always 'drew' the decider role, but the two responders were scripted probabilistic contingencies; no real partners existed. Framing was human, actual counterpart was scripted.)

**Setting:** online

**Stimuli:** Colorful avatars (social task), colorful slot machines (non-social task), varying point magnitudes (10--80), binary feedback (loss vs. no-loss)

**Keywords:** Uncertainty, Volatility, Reinforcement learning, Trait anxiety, Fear of negative evaluation

### Main results and effect sizes

- Main Results:
- Higher learning rates in social vs. non-social task (B = -0.02, 95% CI [-0.03, -0.02], p < .001)
- More stay behavior after no-loss vs. loss (OR = 0.61, 95% CI [0.58, 0.65])
- Feedback x Task interaction on stay/switch behavior (OR = 1.11, 95% CI [1.07, 1.14])
- FNE x Feedback interaction on stay/switch in social task (OR = 0.91, 95% CI [0.85, 0.94])
- FNE main effect on learning rates in social task (B = 0.02, 95% CI [0.00, 0.04], p = .030)
- FNE x Task x Feedback 3-way interaction (OR = 1.04, 95% CI [1.01, 1.08], p = .025)
- Trait anxiety: no significant effect on learning rate adjustment (all ps > .13)
- No significant environment (stable vs. volatile) effect on learning rates (all ps > .59)
- FNE predicted higher uncertainty in social task (B = 0.26, 95% CI [0.07, 0.45], p = .008)

**Effect sizes:**

- Main Results:
- Higher learning rates in social vs. non-social task (B = -0.02, 95% CI [-0.03, -0.02], p < .001)
- More stay behavior after no-loss vs. loss (OR = 0.61, 95% CI [0.58, 0.65])
- Feedback x Task interaction on stay/switch behavior (OR = 1.11, 95% CI [1.07, 1.14])
- FNE x Feedback interaction on stay/switch in social task (OR = 0.91, 95% CI [0.85, 0.94])
- FNE main effect on learning rates in social task (B = 0.02, 95% CI [0.00, 0.04], p = .030)
- FNE x Task x Feedback 3-way interaction (OR = 1.04, 95% CI [1.01, 1.08], p = .025)
- Trait anxiety: no significant effect on learning rate adjustment (all ps > .13)
- No significant environment (stable vs. volatile) effect on learning rates (all ps > .59)
- FNE predicted higher uncertainty in social task (B = 0.26, 95% CI [0.07, 0.45], p = .008)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (two anonymous online "players" acting as responders) [social] |
| Source content | outcome (loss vs. no-loss following trust/investment decision) [social] |
| Target type | other (which responder minimizes losses) [social] |
| Target content | outcome (probability of loss associated with each player) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with probability prediction error (PPE), additive choice rule: 4 learning rates (alpha per task x environment), 1 beta (decision noise), 1 phi (weight for probability vs. magnitude difference in choice). "RW-PPE additive (4 alphas, 1 beta, 1 phi)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_social_stable: learning rate for social stable condition
- alpha_social_volatile: learning rate for social volatile condition
- alpha_nonsocial_stable: learning rate for non-social stable condition
- alpha_nonsocial_volatile: learning rate for non-social volatile condition
- beta: inverse temperature / decision noise
- phi: weight parameter (0-1) for probability difference vs. magnitude difference in choice rule  No parameters are explicitly marked as social-specific in the model; the social dimension is captured by fitting separate alphas per task context.

**Update rule (LLM generated):**

```text
PPE_t = Outcome_t − p(loss_stim1)_t (Eq. 1); p(loss_stim1)_{t+1} = p(loss_stim1)_t + α*(PPE_t) (Eq. 2); p(choose_stim1)_t = 1 / (1 + e^{−β*(φ*Pdiff + (1−φ)*Mdiff)}) (Eq. 5) (Section 2.4.3.1, Computational modeling)
```

**Social term (LLM generated):**

```text
No structurally separate social term; social task (trust game partners) and non-social task (slot machines) share Eqs. 1–5 with condition-specific α (Section 2.4.3.1: 'one α per condition (i.e., volatile and stable in social and non-social tasks), β, and φ')
```

**Social parameter(s):** alpha_social_stable, alpha_social_volatile -- learning rates estimated separately for the social task, capturing social-specific learning speed. No structurally distinct social parameter in the model formula.

**Social parameter, fitted value:** alpha_social_stable

### Model comparison

- 1. Additive model, 4 alphas + 1 beta + 1 phi (6 params) -- WINNING
- 2. Additive model, all parameters varied by condition (varied alphas, betas, phis)
- 3. Additive model, varied phi + alphas by condition
- 4. Additive model with separate loss/no-loss learning rates
- 5. Multiplicative model, 4 alphas + 1 beta + 1 eta (6 params)
- 6. Multiplicative model, all parameters varied by condition
- 7. Multiplicative model, varied eta + alphas by condition
- 8. Multiplicative model with separate loss/no-loss learning rates
- 9. Betrayal aversion model (additive version)
- 10. Betrayal aversion model (multiplicative version)
- (10 models total, compared using BIC
- best additive vs. best multiplicative compared via bootstrapped 95% CI of BIC differences: Median = -15.57, CI [-18.89, -11.56] favoring additive)

**Comparison metric:** BIC (Bayesian Information Criterion); bootstrapped 95% CI of BIC differences for final comparison

**Fitting method:** individual-level-fit (MLE using nloptr on HPC)

**Fitted data:** choice behavior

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Study design:** experiment (social (modified trust game) vs non-social (slot-machine) task context, and stable vs volatile outcome contingencies (within-subject factorial); trait anxiety and fear of negative evaluation measured as covariates)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults (18–36)

**Sample size:** N = 190 (95 female, 95 male; ages 18-36, M = 24.64, SD = 4.32); originally recruited 250, 60 excluded per preregistered and adjusted criteria

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://osf.io/62mc7/; with noted deviations: FNE added post-preregistration as exploratory; consecutive button press criterion modified; depression analyses dropped)

**Role of modeling:** mediator / correlate (Model-estimated learning rates were higher in the social than non-social task; higher fear of negative evaluation was associated with higher learning rates, especially in the social task, whereas trait anxiety showed no significant association.)

**Code / repository:** [https://osf.io/62mc7/](https://osf.io/62mc7/)

**Limitations (from the paper):**

- Online study with limited control over participant environment, potentially yielding noisier data
- healthy sample with low depressive symptom severity precluded depression analyses
- dimensional approach may not generalize to clinical anxiety populations
- task design did not allow separate learning about "better" vs. "worse" stimuli
- FNE findings may be more pronounced with known-identity players
- larger samples with multiple related measures needed to identify symptom-specific dimensions

**Future directions (from the paper):**

- include clinical samples for broader generalization
- use tasks where participants know they are evaluated by others (FNE-relevant)
- replicate in a more controlled laboratory setting
- modify task so participants independently learn social and non-social stimuli
- recruit larger samples with related measures to identify symptom dimensions

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- social_param: MEDIUM -- no structurally distinct social parameter; social dimension captured by separate alpha fitting per task
- wc_3 (simulate): MEDIUM -- parameter recovery implies some simulation, but no explicit pre-fitting simulation described
- wc_8 (validate): MEDIUM -- no formal posterior predictive check; only random-chance comparison
- effect_size: MEDIUM -- most effects reported as regression coefficients (B) and odds ratios with CIs rather than standardized effect sizes (Cohen's d, etc.)

## Task figure

![Task figure](../task_figures/aececc2e97bdbec2b.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aececc2e97bdbec2b_s1` · [Open this study on the review website](../index.html#paper/topel2024a)
