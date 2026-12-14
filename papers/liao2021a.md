# Liao et al. (2021), Study 1 of 2

**Intranasal oxytocin decreases self-oriented learning**

Liao, Z., Huang, L., & Luo, S. (2021). Intranasal oxytocin decreases self-oriented learning. *Psychopharmacology*, *238*, 461–474. https://doi.org/10.1007/s00213-020-05694-7

2021 · peer-reviewed journal · [DOI: 10.1007/s00213-020-05694-7](https://doi.org/10.1007/s00213-020-05694-7)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](liao2021b.md)

Tags: pharmacological, Healthy adults, Pharmacology, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Oxytocin left learning for another person unchanged and instead degraded learning for oneself by making choices more variable rather than by altering how outcomes were used. Any apparent prosocial shift under oxytocin is better read as a reduction in self-focus than as an enhancement of concern for others.

**Research question (LLM generated):** Whether oxytocin shifts reward learning toward benefiting another person relative to oneself.

**Study focus (LLM generated):** Prosocial vs self-oriented reward learning; effect of intranasal oxytocin on learning to obtain rewards for self, for another person, or for no one

**Task description:** In a double-blind, placebo-controlled, between-subjects design, participants self-administered 24 IU intranasal oxytocin or placebo ~30 min before choosing between two abstract symbols rewarded with 70% vs 30% probability, over 144 trials arranged as 3 x 3 blocks of 16 with a new symbol pair each block. Rewards accrued to the participant (self), to a real same-gender partner they had been paired with beforehand (other), or to no one (control).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own choice outcomes (reward feedback — probabilistic in Study 1; gain/loss in Study 2) |
| Target (learns about) | World (stimulus-reward associations); self-oriented vs. other-oriented reward value of stimuli |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_self, α_other, α_noone, β_self, β_other, β_noone |
| θ, social parameter | α₁ |
| Y, fit to | choice behavior |

## Computational level

**Players:** - **Study 1**: Single agent (participant), dyadic (same-gender stranger partner, present but in separate room)
- **Study 2**: Single agent (participant), dyadic (assigned stranger partner)

**Agent constellation:** Individual [medium confidence] (NOTE: the manifest lists only one study_id for this paper, but the paper reports two separate studies (Study 1: Lockwood et al. 2016 self/other/no-one paradigm; Study 2: social version of the Iowa Gambling Task with simultaneous self/other gain-loss outcomes), both single-blind IN-OT vs placebo designs. In both studies the participant is paired with one real-but-unfamiliar same-gender partner whose outcomes are determined by the participant's choices; the partner never acts or reciprocates in real time, matching the same judgment call made for Lockwood et al. (2016).)

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Prosocial and altruistic learning; Self-other distinction; Pharmacological intervention [medium confidence]

**Agent goal:**

- Prediction: Predicting which of two abstract symbols is more likely to deliver a reward (70% vs 30%) in the current block.
- Evaluation: Assigning and updating the value of each symbol as a function of who receives the reward (self, the partner, or no one), indexed by learning rate alpha and choice consistency beta per condition.
- Action / policy: Choosing one of the two symbols on each of 144 trials.

**Partner type:** human (Each participant was paired beforehand with a real, previously unfamiliar same-gender partner who received the rewards earned in the 'other' condition; the partner was present but did not interact during the task.)

**Setting:** lab

**Stimuli:** - **Study 1**: Abstract symbols (9 pairs from 52), binary reward feedback (points)
- **Study 2**: Four colored rectangles (tables), monetary gain/loss outcomes (¥) for self and other displayed simultaneously

**Keywords:** Oxytocin, Self-oriented learning, Reinforcement learning, Choice variability

### Main results and effect sizes

- Study 1 (final N = 96) used the probabilistic reward learning task of Lockwood et al. (2016), 144 trials across self, other and no-one conditions, in a double-blind between-subjects design with 24 IU of intranasal oxytocin or placebo administered about 30 minutes beforehand
- The placebo group reproduced the standard self-advantage (main effect of condition F(2,96) = 8.143, eta_p2 = 0.145; self versus no-one M_D = 0.116, self versus other M_D = 0.073, p = .05), whereas after oxytocin the main effect vanished (F(2,92) = 1.407, p = 0.250) and the self-advantage was reduced (self versus other M_D = 0.034, p = 0.73)
- Oxytocin selectively impaired self-oriented learning (M = 0.69 placebo vs 0.62 oxytocin, F(1,95) = 4.477, p = 0.037, eta_p2 = 0.045) and left prosocial learning intact (M = 0.61 vs 0.58, F(1,95) = 0.740, p = 0.392), confirmed by nonparametric bootstrap (T_Obs = 47), although the condition by treatment interaction did not reach significance (F(2,194) = 1.87, p = 0.157)
- The effect appeared in the first block after feedback began (M_D = 0.088, p = 0.041) and was maintained thereafter
- Model-free and model-based analyses converged on choice consistency rather than learning rate as the mechanism: oxytocin removed the elevated win-stay rate for self-rewards (placebo main effect F(2,96) = 10.136, eta_p2 = 0.174; oxytocin F(2,92) = 0.962, p = 0.386) and raised the inverse temperature in the self condition (M_D = 2.168, F(1,95) = 4.59, p = 0.035), while learning rates did not differ (p = 0.15-0.96)
- Mediation analysis showed the treatment effect on self-oriented learning was partly carried by choice variability, with the direct effect dropping from B = -0.07 (p = 0.037) to B = -0.05 (p = 0.118) once choice variability was included (indirect effect 95% CI [-0.0431, -0.0031])

**Effect sizes:**

- main effect of condition F(2,96) = 8.143, eta_p2 = 0.145; self versus no-one M_D = 0.116, self versus other M_D = 0.073, p = .05; F(2,92) = 1.407, p = 0.250; M = 0.69 placebo vs 0.62 oxytocin, F(1,95) = 4.477, p = 0.037, eta_p2 = 0.045; M = 0.61 vs 0.58, F(1,95) = 0.740, p = 0.392; F(2,194) = 1.87, p = 0.157; placebo main effect F(2,96) = 10.136, eta_p2 = 0.174; oxytocin F(2,92) = 0.962, p = 0.386; M_D = 2.168, F(1,95) = 4.59, p = 0.035

### Source and target

Not coded.

## Algorithmic level

**Winning model:** Rescorla-Wagner: Q_{t+1}(a) = Q_t(a) + alpha x (R_t - Q_t(a)) with softmax choice rule (inverse temperature beta); alpha and beta estimated separately for each participant in each of the three conditions by maximum likelihood, with BIC used to compare the RL model against alternative models (Fig. 1b; supplement).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Study 1:
- α (learning rate; bounded 0–1) — fitted per participant per condition (self, other, no one). No significant OT effect on α.
- β (inverse temperature / choice variability) — fitted per participant per condition. OT group had higher β in self condition (MD = 2.168). Log-transformed for analysis. [Note: paper uses β as exploration/variability, where HIGHER β = MORE random, i.e., this is temperature, not inverse temperature.]  Study 2:
- α₁ (learning rate for self-reward) [S] — IN-OT decreased α₁ in self-oriented individuals (OT: M = 0.05, PL: M = 0.12)
- α₂ (learning rate for other-reward) [S]
- θ (self-interest weight, 0–1) [S] — θ = 1 is completely self-oriented, θ = 0 is completely other-oriented
- β (choice variability / inverse temperature)

**Update rule (LLM generated):**

$$
Q_{t+1}(a) = Q_t(a) + \alpha  \cdot  (R_t - Q_t(a))
$$

**Social term (LLM generated):**

```text
No separate equation: 'We estimated the α and β parameters separately for each participant under the three conditions (self, other and no one)' (Supplement, section 2.1.3), so α_other and β_other apply Eq. (1) to trials where the reward goes to the other person
```

**Social parameter(s):** - θ (self-interest weight): weight given to self-reward vs. other-reward in the combined value function (Study 2) [S] - α₁ vs. α₂: separate learning rates for self vs. other rewards (Study 2) [S]

**Social parameter, fitted value:** α₁ = 0.05

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RL model (α, β) | Rescorla-Wagner | 2 | BIC |
| Null model (α fixed to 0, β free) | null/random | 1 | BIC |
| Fixed Alpha Model (α = 0, β free) | RW variant | 1 | BIC |
| Fixed Beta Model (α free, β = 1) | RW variant | 1 | BIC |
| Comprehensive model (α₁, α₂, θ, β) | Weighted dual RW | 4 | BIC |
| Self model (α, β; self-reward only) | RW | 2 | BIC |
| Other model (α, β; other-reward only) | RW | 2 | BIC |

**Comparison metric:** BIC (summed across participants)

**Fitting method:** individual-level-fit (MLE per participant per condition)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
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

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A — no neuroimaging conducted

## Study methodology, limitations and future directions

**Field of study:** Pharmacology, Psychology

**Method:** behavioral (pharmacological: double-blind, placebo-controlled, between-subjects, intranasal oxytocin)

**Population:** healthy adults (M=19.52 (SD=1.92))

**Sample size:** N = 100 recruited, N = 96 analyzed (oxytocin n = 47, placebo n = 49; 50% female; age 19.52 +/- 1.92 y); 4 excluded (1 non-responder, 3 menstrual-cycle outliers). Chinese university students.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "the interest of individuals was not assessed directly, no conclusion cannot be drawn at this time"
- future studies combining neuroimaging and assessment of interests needed
- Effect of OT not assessed under other social contexts — future studies with different contexts needed to confirm context-independent effect
- "other" partner was unfamiliar (stranger) — effect of OT on prosocial behavior toward strangers is mixed
- future studies could include familiarity factor
- Working memory not directly measured — cannot examine whether working memory interacts with conditions
- Proportions of individualists and prosocial individuals in PL and OT groups were unbalanced and limited
- More trials might be needed to better capture the learning process in Study 2's more demanding task

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- β parameter interpretation: MEDIUM confidence — text and formula appear inconsistent regarding whether β is temperature or inverse temperature
- learning_mode classification: MEDIUM confidence — the "social" element is minimal in Study 1 (learning for an unseen other via instruction only, no social observation)
- Study 2 model formula: HIGH confidence — clearly stated in text (Q_t(a) = θ × Q^S_t(a) + (1−θ) × Q^O_t(a))
- Exact mean fitted parameter values for α and β across all conditions: MEDIUM confidence — some values reported in text (e.g., α for self-oriented individuals in Study 2), but full condition-level means for Study 1 not reported in main text or supplement

## Task figure

![Task figure](../task_figures/aa2d45c0840bbbf7d.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aa2d45c0840bbbf7d_s1` · [Open this study on the review website](../index.html#paper/liao2021a)
