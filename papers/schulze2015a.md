# Schulze et al. (2015), Study 1 of 2

**Of matchers and maximizers: How competition shapes choice under risk and uncertainty**

Schulze, C., van Ravenzwaaij, D., & Newell, B. R. (2015). Of matchers and maximizers: How competition shapes choice under risk and uncertainty. *Cognitive Psychology*, *78*, 78--98. https://doi.org/10.1016/j.cogpsych.2015.03.002

2015 · peer-reviewed journal · [DOI: 10.1016/j.cogpsych.2015.03.002](https://doi.org/10.1016/j.cogpsych.2015.03.002)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: Study 1 · [Study 2](schulze2015b.md)

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Probability matching, usually treated as a failure of individual learning, can be a response to a competitor: people matched when the opponent copied them and maximized when the opponent was indifferent. Choice patterns that look irrational in isolation can be reasonable once the social setting is taken into account.

**Research question (LLM generated):** Whether competing against an opponent changes whether people settle on the best option or spread their choices in proportion to outcome probabilities.

**Study focus (LLM generated):** Competitive reinforcement learning; how competition with a computerized opponent shapes probability matching vs. maximizing in sequential binary choice under uncertainty.

**Task description:** Participants repeatedly chose between two options (light bulbs) over 500 trials, competing against a computerized opponent that either mimicked their strategy or was indifferent. Correct predictions earned 4 cents, split to 2 cents when both agents chose the same correct option; outcome probabilities (.70/.30) were unknown and learned from experience.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Joint outcomes (monetary payoffs determined by own choice, opponent choice, and nature); Source: other (opponent) + world (nature) |
| Target (learns about) | Optimal choice policy (matching vs. maximizing) given opponent behavior; Target: world/action policy |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, c (sensitivity), β (competition weight) |
| θ, social parameter | $\beta$ |
| Y, fit to | choice behavior (trial-by-trial one-step-ahead prediction of binary choice sequence) |

## Computational level

**Players:** Single agent (participant), dyadic (computerized opponent; mimicry or indifferent)

**Agent constellation:** Dyadic-interactive (Participant repeatedly competes against a computerized opponent whose strategy (mimicry vs. indifferent) is explicitly contingent on the participant's own choice behavior, constituting a live two-way exchange each trial.)

**Topic (LLM generated):** Social exchange; Modulators and contexts of learning; Uncertainty and change; Competition; Collective foraging and resource sharing; Uncertainty and change

**Agent goal:**

- Prediction: Predicting which of two light bulbs will illuminate on each trial, and anticipating which option the opponent will take given that convergence halves the payoff.
- Inference: Inferring whether the opponent is mimicking one's own recent choice proportions or is indifferent to them, since this determines which strategy is optimal.
- Evaluation: Valuing each option, in the winning competitive models, as a weighted combination of one's own payoff or accuracy and the opponent's payoff or current choice tendency (social comparison and strategy avoidance terms).
- Action / policy: Converging on a choice policy, probability matching against a mimicking opponent versus probability maximizing against an indifferent one.

**Partner type:** artificial (A computerized opponent; participants were told it had learning abilities like their own and was monitoring and adapting to them, and mimicry-condition participants were told it would base its strategy on their choices. Indifferent opponents replayed a yoked choice-probability sequence.)

**Setting:** lab

**Stimuli:** Two light bulbs (binary choice), monetary payoffs (0/2/4 cents), opponent choice feedback over 10-trial moving window

**Keywords:** Probability matching, Reinforcement learning, Competition, Cognitive models, Decision making

### Main results and effect sizes

- Significant main effect of trial block on high-probability choices (F(4.90, 235.11) = 18.42, p < .001, $\eta^2_p$ = .277, BF = 2.79 x 10^22)
- Significant main effect of competitor type on choice proportions (F(1, 48) = 11.66, p = .001, $\eta^2_p$ = .195, BF = 25.08)
- Mimicry condition approached probability matching (M = .76 by final block); indifferent condition approached maximizing (M = .92 by final block)
- Participants facing mimicry opponents were 2.17 times more likely to probability match; those facing indifferent opponents were 2.40 times more likely to maximize
- All competitive RL models outperformed individual RL model: Individual RL vs. Payoff Comparison (BF = 6.50), vs. Goal Separation (BF = 24.66), vs. Strategy Avoidance (BF = 10.69)

**Effect sizes:**

- $\eta^2_p$ = .277 (trial block), $\eta^2_p$ = .195 (competitor type), $\eta^2_p$ = .041 (interaction); OR = 2.17 (matching likelihood, mimicry), OR = 2.40 (maximizing likelihood, indifferent); BF = 25.08 (competitor type effect); BF = 6.50, 24.66, 10.69 (competitive models vs. individual RL)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (computerized opponent) [social] |
| Source content | outcome (monetary payoff, which is jointly determined) [non-social] |
| Target type | world (which option is more rewarding given opponent behavior) [non-social] |
| Target content | action/policy (optimal choice strategy -- matching vs. maximizing) [non-social] |

## Algorithmic level

**Winning model:** Competitive Strategy Avoidance RL (Model 4): $p_{t+1}(i) = (1 - \beta) \cdot \frac{e^{\theta \cdot q_t(i)}}{e^{\theta \cdot q_t(j)} + e^{\theta \cdot q_t(i)}} + \beta \cdot s_t(j)$; utility \$u_t(i) = g_t(i)\$ (accuracy); 3 params: $\alpha$, c (sensitivity), $\beta$ (competition weight). Note: best in Exp 1 numerically but not significantly better than other competitive models.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning with social strategy integration

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- $\alpha$ (learning rate): Mimicry M = .05 (SD = .10), Indifferent M = .07 (SD = .14)
- c (sensitivity constant, transformed: $\theta = 3^{10 \cdot c - 1}$): Mimicry M = .26 (SD = .26), Indifferent M = .31 (SD = .26)
- $\beta$ [S] (competition weight -- strategy avoidance): Mimicry M = .08 (SD = .11), Indifferent M = .02 (SD = .07); significantly different between conditions (p = .029, BF = 2.16)

**Update rule (LLM generated):**

$$
q_t(i) = q_{t-1}(i) + \alpha  \cdot  [u_t(i) - q_{t-1}(i)]
$$

**Social term (LLM generated):**

$$
p_{t+1}(i) = (1 - \beta ) \cdot  e^{\theta  q_t(i)} / (e^{\theta  q_t(j)} + e^{\theta  q_t(i)}) + \beta  \cdot  s_t(j)
$$

**Social parameter(s):** $\beta$ [S] -- competition parameter governing the weight assigned to avoiding the opponent's current choice strategy (opponent's choice proportion to alternative option over past 10 trials). Higher values indicate stronger opponent strategy avoidance.

**Social parameter, fitted value:** $\beta$ = 2.16

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Stationary baseline | statistical | 1 | AIC |
| M1: Individual RL | Rescorla-Wagner | 2 | AIC |
| M2: Competitive Payoff Comparison | Rescorla-Wagner + inequity aversion | 3 | AIC |
| M3: Competitive Goal Separation | Rescorla-Wagner + dual-goal utility | 3 | AIC |
| M4: Competitive Strategy Avoidance | Rescorla-Wagner + opponent strategy avoidance | 3 | AIC |

**Comparison metric:** AIC (specifically $\Delta$AIC between each learning model and stationary baseline); Bayesian t-tests and repeated-measures ANOVA on $\Delta$AIC across models

**Fitting method:** individual-level-fit (MLE via particle swarm optimization, 24 particles per individual)

**Fitted data:** choice behavior (trial-by-trial one-step-ahead prediction of binary choice sequence)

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

**Key regions:** N/A (behavioral study only)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (computerized opponent type (imitative/mimicry vs indifferent), between-subjects)

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults (M=18.92 (SD=1.19))

**Sample size:** N = 50 (25 mimicry, 25 indifferent); 35 female; mean age 18.92 (SD = 1.19)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (The added competition parameter beta was significantly higher in the mimicry than the indifferent opponent condition, whereas learning rate and choice sensitivity did not differ between conditions.)

**Code / repository:** not reported

**Limitations (from the paper):**

- the relative importance of these different competitive learning mechanisms remains ambiguous" (competitive models fit comparably well)
- "various levels of process complexity may have contributed to competitive probability matching"
- extensions to face-to-face interactions and real human opponents are needed
- the over-learning account of matching as transferred from competitive environments is speculative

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

Study ID `a6de40ea666d052f4_s1` · [Open this study on the review website](../index.html#paper/schulze2015a)
