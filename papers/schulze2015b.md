# Schulze et al. (2015), Study 2 of 2

**Of matchers and maximizers: How competition shapes choice under risk and uncertainty**

Schulze, C., van Ravenzwaaij, D., & Newell, B. R. (2015). Of matchers and maximizers: How competition shapes choice under risk and uncertainty. *Cognitive Psychology*, *78*, 78--98. https://doi.org/10.1016/j.cogpsych.2015.03.002

2015 · peer-reviewed journal · [DOI: 10.1016/j.cogpsych.2015.03.002](https://doi.org/10.1016/j.cogpsych.2015.03.002)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](schulze2015a.md) · Study 2

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Competition changed choices even when there was nothing left to learn about the environment, so the effect reflects strategic adjustment to the opponent rather than incomplete knowledge of the odds. Models of individual learning applied to these tasks will misattribute a social response to a defect in learning.

**Research question (LLM generated):** Whether competition shapes choice in the same way when the outcome probabilities are stated in advance rather than learned from experience.

**Study focus (LLM generated):** Competitive reinforcement learning under risk; how competition shapes probability matching vs. maximizing when outcome probabilities are known (described).

**Task description:** Participants predicted the outcome of a 10-sided die (7 green, 3 red) over 300 trials, competing against a computerized opponent (mimicry or indifferent). Outcome probabilities were disclosed at the start; correct predictions earned 4 cents, split to 2 when both chose correctly.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Joint outcomes from own choice + opponent choice + die outcome; Source: other (opponent) + world (die) |
| Target (learns about) | Optimal choice policy given opponent type; Target: world/action policy |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, c (sensitivity), β (competition weight) |
| θ, social parameter | $\beta$ [S] |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (computerized opponent; mimicry or indifferent)

**Agent constellation:** Dyadic-interactive (Same paradigm as Study 1 (die-prediction version) with a computerized opponent (mimicry or indifferent) whose behavior is contingent on the participant; live two-way dyadic exchange.)

**Topic (LLM generated):** Social exchange; Competition; Collective foraging and resource sharing

**Agent goal:**

- Prediction: Predicting the outcome of each roll of a ten-sided die with seven green and three red sides, whose probabilities were disclosed in advance.
- Inference: Inferring whether the computerized opponent is imitating the participant's choice proportions or ignoring them, which is the only remaining source of uncertainty in the task.
- Evaluation: Valuing each color as a combination of its own payoff or accuracy and the opponent's expected choice, per the competitive learning models carried over unchanged from Experiment 1.
- Action / policy: Adopting probability matching against the mimicking opponent or probability maximizing against the indifferent opponent over six blocks of 50 trials.

**Partner type:** artificial (Computerized opponent, mimicry or indifferent, implemented exactly as in Experiment 1.)

**Setting:** lab

**Stimuli:** 10-sided die (7 green/3 red), RED/GREEN buttons, monetary payoffs (0/2/4 cents), opponent choice feedback

**Keywords:** Probability matching, Reinforcement learning, Competition, Cognitive models, Decision making

### Main results and effect sizes

- Significant main effect of trial block (F(3.29, 157.72) = 9.78, p < .001, $\eta^2_p$ = .169, BF = 434716.13)
- Significant main effect of competitor type (F(1, 48) = 5.16, p = .028, $\eta^2_p$ = .097, BF = 2.36)
- Indifferent condition approached maximizing (M = .89 final block); mimicry condition over-matched (M = .81 final block, started at .72)
- Participants facing indifferent opponents were 6.69 times more likely to maximize; mimicry participants 3.05 times more likely to match
- Strategy Avoidance model significantly outperformed Individual RL (BF = 290.50), Payoff Comparison (BF = 1274.85), and Goal Separation (BF = 77.96)

**Effect sizes:**

- $\eta^2_p$ = .169 (trial block), $\eta^2_p$ = .097 (competitor type), $\eta^2_p$ = .049 (interaction); OR = 6.69 (maximizing, indifferent), OR = 3.05 (matching, mimicry); BF = 2.36 (competitor type); BF = 290.50 (Strategy Avoidance vs. Individual RL)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (computerized opponent) [social] |
| Source content | outcome (monetary payoff, jointly determined) [non-social] |
| Target type | world (which strategy is optimal given opponent) [non-social] |
| Target content | action/policy (optimal choice strategy) [non-social] |

## Algorithmic level

**Winning model:** MEDIUM confidence -- Strategy Avoidance was numerically best but not significantly better than other competitive models in Experiment 1; it was only clearly superior in Experiment 2.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning with social strategy integration

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- LOW confidence for exact Table 4 values -- the OCR did not cleanly render Table 4; values are taken from text discussion.
- **$\beta$ competition parameter significance (Study 2)**: LOW confidence -- BF = 1.46 is anecdotal evidence only.

**Update rule (LLM generated):**

$$
q_t(i) = q_{t-1}(i) + \alpha  \cdot  [u_t(i) - q_{t-1}(i)]
$$

**Social term (LLM generated):**

$$
p_{t+1}(i) = (1 - \beta ) \cdot  e^{\theta  q_t(i)} / (e^{\theta  q_t(j)} + e^{\theta  q_t(i)}) + \beta  \cdot  s_t(j)
$$

**Social parameter(s):** $\beta$ [S] -- competition parameter governing weight of opponent strategy avoidance in choice rule. Significantly higher in mimicry than indifferent condition.

**Social parameter, fitted value:** $\beta$ [S]

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Stationary baseline | statistical | 1 | AIC |
| M1: Individual RL | Rescorla-Wagner | 2 | AIC |
| M2: Competitive Payoff Comparison | Rescorla-Wagner + inequity aversion | 3 | AIC |
| M3: Competitive Goal Separation | Rescorla-Wagner + dual-goal utility | 3 | AIC |
| M4: Competitive Strategy Avoidance | Rescorla-Wagner + opponent strategy avoidance | 3 | AIC |

**Comparison metric:** AIC ($\Delta$AIC); Bayesian t-tests; repeated measures ANOVA

**Fitting method:** individual-level-fit (MLE via particle swarm optimization)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (computerized opponent type (imitative/mimicry vs indifferent), between-subjects)

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults (M=19.00 (SD=2.19))

**Sample size:** N = 50 (25 mimicry, 25 indifferent); 29 female; mean age 19.00 (SD = 2.19)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (The added competition parameter beta was significantly higher in the mimicry than the indifferent opponent condition, whereas learning rate and choice sensitivity did not differ between conditions.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Same as Study 1 (shared General Discussion). "The overall performance of all evaluated learning models was lower than reported for Experiment 1"
- extension to face-to-face interactions needed
- competitive mechanisms remain partially ambiguous.

**Future directions (from the paper):**

- If two decision makers would interact in the competitive binary choice paradigm introduced here... optimal responding would require both coordination and trust from the interacting decision makers.
- Examination of strategic interactions under risk and uncertainty in similar sequential choice contexts would provide an interesting future avenue for this research.
- Extensions of this computerized paradigm to competitive face-to-face interactions border the intersection of research on strategic games under uncertainty and human foraging situations.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Task figure

![Task figure](../task_figures/a6de40ea666d052f4.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a6de40ea666d052f4_s2` · [Open this study on the review website](../index.html#paper/schulze2015b)
