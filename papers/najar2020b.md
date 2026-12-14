# Najar et al. (2020), Study 2 of 2

**The actions of others act as a pseudo-reward to drive imitation in the context of social reinforcement learning**

Najar, A., Bonnet, E., Bahrami, B., & Palminteri, S. (2020). The actions of others act as a pseudo-reward to drive imitation in the context of social reinforcement learning. *PLoS Biology*, 18(12), e3001028. https://doi.org/10.1371/journal.pbio.3001028

2020 · peer-reviewed journal · [DOI: 10.1371/journal.pbio.3001028](https://doi.org/10.1371/journal.pbio.3001028) · [code/repository](https://github.com/hrl-team/mfree_imitation/.AIC)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: [Study 1](najar2020a.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants exposed only to a skilled demonstrator still folded observed choices into value, while those exposed only to an unskilled one were described by learning from their own outcomes alone. Adjusting how much to copy does not require a direct comparison between models, and disregarding a poor model is the outcome rather than copying it and then correcting.

**Research question (LLM generated):** Whether the calibration of imitation to demonstrator skill survives when each person only ever sees one demonstrator and so cannot compare.

**Study focus (LLM generated):** Computational form of imitation in observational reinforcement learning; modulation of imitation by demonstrator skill manipulated between subjects

**Task description:** Same two-symbol probabilistic instrumental learning task with alternating private and observational (choice-only) trials, but with less discriminable reward contingencies (60/40) and 300 trials. Each participant was exposed to only one demonstrator type, skilled or unskilled, so demonstrator skill was manipulated between subjects.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (demonstrator's choices on the same stimulus pair); source: other. |
| Target (learns about) | World (stimulus-reward contingencies / which stimulus maximizes reward); target: world. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_p (private reward learning rate), α_i (imitation learning rate), β (softmax inverse temperature), κ (choice autocorrelation) |
| θ, social parameter | $\alpha_i$ |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant/learner), single demonstrator (computer-controlled in Exp 1-2; recorded real participant in Exp 3). Exp 3 additionally manipulated whether the demonstrator's IQ was visible.

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Learning strategies, modalities and selection; Advice, instruction and communicated information; Imitation; Observational learning; Copy strategies; Individual versus social learning trade-off; Source credibility and expertise

**Agent goal:**

- Prediction: Predicting which of two abstract symbols is more likely to win a point under less discriminable 60/40 contingencies.
- Inference: Inferring demonstrator skill from agreement between the demonstrator's choices and the learner's own value estimates, used to modulate the imitation learning rate (meta-VS beat VS: MF 0.59, XP 0.90).
- Evaluation: Updating the value of each symbol from own outcomes and, under value shaping, from the demonstrator's choice acting as a surrogate reward.
- Action / policy: Choosing which symbol to select on private trials, including whether to follow the demonstrated option.

**Partner type:** artificial (Computer-generated demonstrations drawn from Bernoulli distributions; participants were recruited in pairs and believed they were observing the other participant.)

**Setting:** lab

**Stimuli:** Abstract visual symbols (pairs), binary reward feedback (win/lose a point), demonstrator's choice highlighted on the same symbol pair; question mark replacing demonstrator's outcome.

### Main results and effect sizes

- Experiment 2 (N = 44: 22 with a skilled and 22 with an unskilled demonstrator, 300 trials, stable 60/40 contingencies) moved the skill manipulation between participants, so that no one could compare the two demonstrator types
- The model comparison replicated, with value shaping winning overall and the plain Rescorla-Wagner model winning in the unskilled condition, and the simulation-based falsification of decision biasing held in this experiment too
- Private reward learning rates again exceeded imitation learning rates, more pronounced against the unskilled demonstrator (V = 251, p = 1.43e-06) and still detectable against the skilled one (V = 200, p = 0.0156)
- Imitation was still modulated by skill (rank-sum W = 137, p = 0.0131) with no difference in the non-social parameters (all p > 0.2), but the modulation was weaker than in Experiment 1, which the authors attribute to participants there being able to compare both demonstrator types directly
- The meta-learning model again beat static value shaping (model frequency 0.59, exceedance probability 0.9) and reproduced the modulation (W = 88, p = 1.74e-04)
- Generalizing to a third, previously published dataset (N = 302) with drifting rather than stable contingencies, real rather than computerized demonstrators and a 1:2 ratio of observational to private trials, value shaping again won (model frequency 0.53, exceedance probability 0.97) and private learning rates again exceeded imitation rates (V = 42747, p < 2.2e-16); there the demonstrators differed by only about 20 percentage points in accuracy, and imitation was modulated by skill (F(1,298) = 8.501, p = 0.0038) only when participants were told the demonstrator's IQ (interaction F(1,298) = 5.248, p = 0.0227; visible W = 2092, p = 2.36e-04; hidden W = 2634, p = 0.7544), indicating that a small performance gap is not enough to modulate imitation endogenously but that exogenous reputational cues can

**Effect sizes:**

- V = 251, p = 1.43e-06; V = 200, p = 0.0156; rank-sum W = 137, p = 0.0131; W = 88, p = 1.74e-04; V = 42747, p < 2.2e-16; F(1,298) = 8.501, p = 0.0038; interaction F(1,298) = 5.248, p = 0.0227; visible W = 2092, p = 2.36e-04; hidden W = 2634, p = 0.7544

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (demonstrator) [social] |
| Source content | action/policy (demonstrator's choices on same stimulus pair) [social] |
| Target type | world (stimulus-reward associations) [non-social] |
| Target content | outcome (which stimulus is reward-maximizing) [non-social] |

## Algorithmic level

**Winning model:** Value shaping (VS) overall, but with a subgroup dissociation: participants in the unskilled-demonstrator condition were best explained by plain Rescorla-Wagner (MF = 0.63, XP = 0.89) while those in the skilled-demonstrator condition were best explained by VS. meta-VS outperformed VS overall (MF = 0.59, XP = 0.90).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (social pseudo-reward integration)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- $\alpha_p$: private reward learning rate (Exp 1: significantly higher than $\alpha_i$; Exp 2 SD: significantly higher than $\alpha_i$; exact mean fitted values not reported in main text)
- $\alpha_i$: imitation learning rate [S] (higher for SD than UD condition; exact mean fitted values not reported in main text)
- $\beta$: softmax inverse temperature
- $\kappa$: choice autocorrelation parameter
- For meta-VS: $\alpha_m$: auxiliary meta-learning rate for dynamically updating $\alpha_i$ [S]

**Update rule (LLM generated):**

$$
Q(c) \leftarrow  Q(c) + \alpha _p \cdot  [r - Q(c)]
$$

**Social term (LLM generated):**

```text
Value shaping, demonstrated action d treated as a pseudo-reward: Q(d) ← Q(d) + α_i · [1 − Q(d)] (Eq. 7) and VS2 symmetric update Q(d̄) ← Q(d̄) + α_i · [−1 − Q(d̄)] (Eq. 8, Methods 'Value shaping', p. 19); meta-VS: α_i(s) ← α_i(s) + α_m · (τ − α_i(s)), τ = 1 if Q(d) = max(Q(d), Q(d̄)), 0 otherwise (Methods 'Meta-learning', p. 19)
```

**Social parameter(s):** $\alpha_i$ — imitation learning rate: governs how strongly the demonstrator's choice acts as a pseudo-reward to update the learner's value function. In the meta-VS model, $\alpha_m$ governs how quickly the learner infers the demonstrator's skill to modulate imitation.

**Social parameter, fitted value:** $\alpha_i$

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RW (RW2, symmetric update) | Rescorla-Wagner | 3 | AIC |
| DB (DB6, symmetric value update + accumulation) | Decision biasing (Rescorla-Wagner + policy bias) | 4 | AIC |
| MB (MB9, symmetric value update for both demonstrator model and action bias) | Model-based imitation (inverse RL + action bias) | 4 | AIC |
| VS (VS2, symmetric value shaping) | Rescorla-Wagner with value shaping | 4 | AIC |
| meta-VS (dynamic imitation rate) | Rescorla-Wagner with meta-learning value shaping | 4 | AIC |

**Comparison metric:** AIC (Akaike Information Criterion), fed into random-effects Bayesian model selection (mbb-vb-toolbox) to estimate model frequencies and exceedance probabilities.

**Fitting method:** individual-level-fit (MLE with fmincon in Matlab, parameters constrained 0 < $\alpha$ < 1, 0 < $\beta$ < +$\infty$; parameter estimates obtained via LPP maximization with weakly informative priors: inverse temperature gamma(1.2, 5), learning rates beta(1.1, 1.1))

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

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging; paper discusses putative neural bases speculatively citing ventral striatum and ventral prefrontal cortex from prior work, but no original neural data)

### Peak coordinates (MNI)

N/A — no neuroimaging data collected

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults (M=24.5)

**Sample size:** N = 44 in two between-subject groups: skilled-demonstrator group n = 22 (9 male, 13 female; mean age 24.9 +/- 3.5) and unskilled-demonstrator group n = 22 (11 male, 11 female; mean age 26.4 +/- 3.9). New participants, no overlap with Experiment 1.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** [https://github.com/hrl-team/mfree_imitation/.AIC](https://github.com/hrl-team/mfree_imitation/.AIC)

**Limitations (from the paper):**

- Our experiments leave unanswered whether the same results would hold in a situation where the Demonstrator's actions are observable"
- "the distinction between reward shaping, VS, and policy shaping cannot be addressed in single-step problems such as in our task — further research using multistep reinforcement learning paradigms is needed"
- "a caveat of our implementation is that it supposes that the initial imitation learning rate is 0, a simplifying assumption that may not reflect many real-life situations"
- "whether or not the difference between reward and imitation learning rates changes as a function of task-related factors (e.g., task difficulty) or interindividual differences (e.g., age of the participants and pathological states) remains to be established

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: none |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM — exact mean fitted values for $\alpha_p$, $\alpha_i$, $\beta$, $\kappa$ not reported numerically in main text; only statistical comparisons and figures shown.
- effect_size: MEDIUM — no standard effect sizes (d, r, $\eta^2$) reported; only test statistics and model comparison metrics.

## Task figure

![Task figure](../task_figures/a9c7e220f549232d0.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a9c7e220f549232d0_s2` · [Open this study on the review website](../index.html#paper/najar2020b)
