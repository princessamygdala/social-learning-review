# Liao et al. (2021), Study 2 of 2

**Intranasal oxytocin decreases self-oriented learning**

Liao, Z., Huang, L., & Luo, S. (2021). Intranasal oxytocin decreases self-oriented learning. *Psychopharmacology*, *238*, 461–474. https://doi.org/10.1007/s00213-020-05694-7

2021 · peer-reviewed journal · [DOI: 10.1007/s00213-020-05694-7](https://doi.org/10.1007/s00213-020-05694-7)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](liao2021a.md) · Study 2

Tags: pharmacological, Healthy adults, Pharmacology, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** When self and partner outcomes were delivered jointly, oxytocin again reduced learning driven by one's own gains rather than raising the weight on the partner's, and it did so only in participants whose baseline social value orientation was individualistic. The drug acts on the self side of the trade-off and its effect depends on where a person already sits on that trade-off.

**Research question (LLM generated):** Whether oxytocin changes the relative weighting of one's own and another person's outcomes when both arrive together from the same choice.

**Study focus (LLM generated):** Joint self-other reward learning under oxytocin; how the relative weighting of self- versus other-related outcome values shapes learning when both outcomes arrive together

**Task description:** In a separate sample using the same double-blind between-subjects oxytocin/placebo procedure, participants completed 100 trials of an altered Iowa gambling task, choosing within 3 s one of four 'tables' that simultaneously delivered a gain or loss for themselves and for an assigned partner (2 x 2 orthogonal design: S+/O+, S+/O-, S-/O+, S-/O-). Running totals for both the participant and the partner were displayed on every trial, and the task ended without warning after 100 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own choice outcomes (reward feedback — probabilistic in Study 1; gain/loss in Study 2) |
| Target (learns about) | World (stimulus-reward associations); self-oriented vs. other-oriented reward value of stimuli |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α₁ (self-reward learning rate), α₂ (other-reward learning rate), θ (self-interest weight), β |
| θ, social parameter | α₁ |
| Y, fit to | choice behavior |

## Computational level

**Players:** - **Study 1**: Single agent (participant), dyadic (same-gender stranger partner, present but in separate room)
- **Study 2**: Single agent (participant), dyadic (assigned stranger partner)

**Agent constellation:** Individual

**Topic (LLM generated):** Affective, moral and prosocial learning; Modulators and contexts of learning; Prosocial and altruistic learning; Self-other distinction; Pharmacological intervention; Motivation and social value orientation [medium confidence]

**Agent goal:**

- Prediction: Predicting which of the four tables yields net gains for the self and which for the partner across 100 trials.
- Evaluation: Combining the separately learned self-value QS and other-value QO of each table into a single decision value using the fitted weight theta (0 = fully other-interested, 1 = fully self-interested).
- Action / policy: Selecting one of four tables within 3 s on each trial.

**Partner type:** human (Each participant was assigned a real partner whose running gains and losses were displayed alongside their own on every trial.)

**Setting:** lab

**Stimuli:** - **Study 1**: Abstract symbols (9 pairs from 52), binary reward feedback (points)
- **Study 2**: Four colored rectangles (tables), monetary gain/loss outcomes (¥) for self and other displayed simultaneously

**Keywords:** Oxytocin, Self-oriented learning, Reinforcement learning, Choice variability

### Main results and effect sizes

- Study 2 (N = 107; 101 with classifiable social value orientation) used a social gambling task adapted from the Iowa gambling task, in which each of four decks paid out to the participant and to a partner in a fully crossed 2 x 2 gain/loss design over 100 trials, so that self- and other-rewards arrive jointly on every choice rather than in separate blocks
- Model comparison by BIC favored a comprehensive model in which the value of a deck is a weighted combination of separately updated self- and other-related values, with the weight theta fitted per participant, over models tracking only self-rewards or only other-rewards
- The self-advantage replicated (main effect of condition F(1,105) = 41.634, eta_p2 = 0.284) and oxytocin again selectively reduced learning for self-rewards (M_D = 13.732, p = 0.040) and not for other-rewards (M_D = 7.682, p = 0.291); under oxytocin, learning for the other person was no longer better than chance (t = 1.22, p = 0.228) although this was not a reliable treatment difference
- As in Study 1 the effect emerged from block 1 and persisted to the end (M_D = 2.732, p = 0.037; bootstrap T_Obs = 51, p = 0.048), and was again accompanied by reduced win-stay for self-rewards (39.9% vs 50.9%) and greater choice variability in the self-specific model parameter (M = 14.17 placebo vs 18.94 oxytocin, F(1,105) = 3.918, p = 0.050)
- Social value orientation moderated the effect: oxytocin decreased self-oriented learning in self-oriented individuals (M = 54.25 placebo vs 36.33 oxytocin, F(1,33) = 11.926, p = 0.002, eta_p2 = 0.265) but not in prosocial ones (18.95 vs 31.20, F(1,64) = 0.340, p = 0.562), with a significant treatment by orientation interaction (F(1,97) = 4.509, p = 0.036)
- The same moderation appeared at the parameter level, with oxytocin lowering the self-reward learning rate in self-oriented individuals (0.12 vs 0.05, F(1,33) = 4.954, p = 0.033, eta_p2 = 0.131) but not in prosocial ones (F(1,64) = 0.056, p = 0.814), while the effect on choice variability did not differ by orientation (F(1,97) = 0.148, p = 0.701)
- Where Study 1 located the oxytocin effect in choice consistency, Study 2 finds a learning-rate effect as well, but only in self-oriented individuals, which the authors read as oxytocin narrowing the self-other gap by acting on those who start with the largest gap

**Effect sizes:**

- main effect of condition F(1,105) = 41.634, eta_p2 = 0.284; t = 1.22, p = 0.228; M = 14.17 placebo vs 18.94 oxytocin, F(1,105) = 3.918, p = 0.050; M = 54.25 placebo vs 36.33 oxytocin, F(1,33) = 11.926, p = 0.002, eta_p2 = 0.265; 18.95 vs 31.20, F(1,64) = 0.340, p = 0.562; F(1,97) = 4.509, p = 0.036; 0.12 vs 0.05, F(1,33) = 4.954, p = 0.033, eta_p2 = 0.131; F(1,64) = 0.056, p = 0.814; F(1,97) = 0.148, p = 0.701

### Source and target

Not coded.

## Algorithmic level

**Winning model:** 'Comprehensive' RL model: Q_t(a) = theta x Q^S_t(a) + (1 - theta) x Q^O_t(a), with separately updated self and other values Q^S_{t+1}(a) = Q^S_t(a) + alpha1 x (R^S_t - Q^S_t(a)) and Q^O_{t+1}(a) = Q^O_t(a) + alpha2 x (R^O_t - Q^O_t(a)); theta in [0,1] is the self- vs other-interest weight fitted per participant. It outperformed a self-only model and an other-only model by BIC.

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

```text
QS_{t+1}(a) = QS_t(a) + α1 · (RS_t − QS_t(a)); QO_{t+1}(a) = QO_t(a) + α2 · (RO_t − QO_t(a)) (Study 2 'Reinforcement learning model', p. 468); softmax choice as in Study 1 Eq. (2)
```

**Social term (LLM generated):**

```text
Q_t(a) = θ · QS_t(a) + (1 − θ) · QO_t(a) (Study 2, p. 468), 'The parameter θ ranged between 0 (completely other-interest oriented) and 1 (completely self-interest oriented)'; α2 is the learning rate for the other's reward RO_t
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

**Method:** pharmacological / behavioral

**Population:** healthy adults (M=19.52 (SD=1.92))

**Sample size:** N = 107 healthy Chinese students (57 male, 50 female; age 19.58 +/- 1.87 y), randomized to oxytocin n = 53 or placebo n = 54; N = 101 for Social Value Orientation-related analyses after excluding 6 participants (5.6%) who could not be classified by the SVO scale.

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

Study ID `aa2d45c0840bbbf7d_s2` · [Open this study on the review website](../index.html#paper/liao2021b)
