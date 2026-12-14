# Hackel et al. (2020), Study 1 of 2

**Reinforcement learning in social interaction: The distinguishing role of trait inference**

Hackel, L. M., Mende-Siedlecki, P., & Amodio, D. M. (2020). Reinforcement learning in social interaction: The distinguishing role of trait inference. *Journal of Experimental Social Psychology*, *88*, 103948. https://doi.org/10.1016/j.jesp.2019.103948

2020 · peer-reviewed journal · [DOI: 10.1016/j.jesp.2019.103948](https://doi.org/10.1016/j.jesp.2019.103948) · [code/repository](https://osf.io/gxdeu/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: Study 1 · [Study 2](hackel2020b.md)

Tags: preregistered, code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** With human partners people leaned on the trait-diagnostic part of the feedback, how generously the partner shared, whereas with slot machines they leaned on the payout received. The same reinforcement signals are therefore routed into a trait inference when the target is a person, and how strongly someone did this predicted how much they later liked the generous partners.

**Research question (LLM generated):** Whether people learn something different from identical feedback when it comes from a person rather than from a machine.

**Study focus (LLM generated):** Trait (generosity) versus reward learning in social vs non-social reinforcement; social influence on what is learned from feedback

**Task description:** Participants were told they would interact with either four other MTurk workers ('Deciders') or four computerized slot machines (between-subjects), each represented by a fractal image, and on each of 72 learning trials chose one of two targets and saw the points received and the point pool available (i.e., the target's generosity). They then completed 72 test-phase choices with point pools displayed but no feedback, followed by liking ratings of each target.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (human partners) or world (slot machines); monetary feedback indicating reward amount and proportion shared (generosity) |
| Target (learns about) | Other's trait characteristics (generosity) and reward value (human condition); object's payout value and proportion (slot condition) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | w (reward vs generosity weighting), learning rate(s), β (softmax); exact set in Supplemental Methods/Table S1, not available |
| θ, social parameter | *w* |
| Y, fit to | choice behavior |

## Computational level

**Players:** - Study 1: Single agent (participant), multi-target (4 human partners OR 4 slot machines; between-subjects)
- Study 2: Single agent (participant), multi-target (4 humans AND 4 slot machines; within-subjects, counterbalanced)

**Agent constellation:** Group (Participants repeatedly choose between 2 of 4 distinct targets (human partners or slot machines) and learn separate reward/generosity profiles for each across many trials; targets are non-responsive but there are multiple simultaneous learning targets without an explicit network structure, matching Group. Both Study 1 (between-subjects) and Study 2 (within-subjects) share this same multi-target structure.)

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Trait and impression learning; Social affiliation and relational value

**Agent goal:**

- Prediction: Predicting how many points each target will hand over on the next trial and what proportion of its available pool it will share.
- Inference: Inferring each target's generosity, that is, the stable proportion of the available point pool it tends to share, independently of the absolute reward it delivers.
- Evaluation: Combining learned reward value and learned generosity through the weighting parameter w into a single value used for choice, and expressing the result as post-task liking ratings of each target.

**Partner type:** artificial (Between-subjects framing manipulation: identical fractal-image targets were described either as four previous MTurk 'Deciders' or as four computerized slot machines, but all feedback was generated from matched distributions with Gaussian noise, so no real counterpart existed in either condition.)

**Setting:** online

**Stimuli:** Abstract fractal images, numerical monetary feedback (points received, point pool available)

**Keywords:** Social cognition, Trait, Learning, Reward

### Main results and effect sizes

- Study 1 (170 recruited, 138 analyzed: 70 in the human condition and 68 in the slot condition) was preregistered and matched the social and non-social tasks tightly, using identical fractal stimuli, identical wording for feedback, and reward and generosity distributions scaled so both signals were equally learnable, so any difference could only come from the social framing
- The computational model weighted trial-by-trial learning from reward value against learning from generosity (proportion shared) with a single parameter w running from 0, reliance on reward alone, to 1, reliance on generosity alone
- The weighting parameter was higher for human partners (median = .57) than slot machines (median = .26; z = -3.78, rank sum), so participants learned relatively more from the trait signal when told they were interacting with people and more from the reward signal when told they were interacting with machines, even though the targets behaved identically
- Explicit evaluations followed the same split: reward value influenced liking of slots more than humans (Reward x Target Type F(1,136) = 16.76, eta_p2 = 0.11; slots F(1,69) = 75.81, eta_p2 = 0.52; humans F(1,67) = 20.55, eta_p2 = 0.23) while generosity influenced liking of humans more than slots (Generosity x Target Type F(1,136) = 9.58, p = .002, eta_p2 = 0.07; humans F(1,67) = 79.21, eta_p2 = 0.54; slots F(1,69) = 17.45, eta_p2 = 0.20)
- Individual learning style predicted individual evaluation criteria (r(136) = 0.72 between w and a difference score indexing generosity-based versus reward-based liking), so the same parameter that describes learning also describes what each participant came to value
- Note that ignoring generosity entirely and learning only from reward would have maximized earnings in the learning phase, so the social framing led people to prioritize a signal that was not payoff-optimal

**Effect sizes:**

- median = .26; z = -3.78, rank sum; Reward x Target Type F(1,136) = 16.76, eta_p2 = 0.11; slots F(1,69) = 75.81, eta_p2 = 0.52; humans F(1,67) = 20.55, eta_p2 = 0.23; Generosity x Target Type F(1,136) = 9.58, p = .002, eta_p2 = 0.07; humans F(1,67) = 79.21, eta_p2 = 0.54; slots F(1,69) = 17.45, eta_p2 = 0.20; r(136) = 0.72 between w and a difference score indexing generosity-based versus reward-based liking

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (human partners / "Deciders") — in human condition [social] |
| Source content | outcome (monetary reward amount + proportion of pool shared) [non-social] |
| Target type | other (human partners) — in human condition [social] |
| Target content | state (mental state; trait generosity) + outcome (reward value) — in human condition [social] |

## Algorithmic level

**Winning model:** Single Rescorla-Wagner-type dual-value model (validated in Hackel et al., 2015): separate trial-wise updating of reward value and generosity, integrated at choice by a weighting parameter w (0 = reward only, 1 = generosity only) in a softmax. Median w = 0.57 (human) vs 0.26 (slot). Fit to learning AND test phase data. Full specification only in Supplemental Methods/Table S1, which is not available in papers/.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (dual-signal)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α_reward: learning rate for reward value [fitted values in Supplemental Table S1 — not accessible]
- α_generosity: learning rate for generosity/trait feedback [fitted values in Supplemental Table S1 — not accessible]
- *w*: weighting parameter balancing reward (w=0) vs. generosity (w=1) feedback on choice [S] — Study 1: median = 0.57 (human), 0.26 (slot); Study 2: median = 0.55 (human), 0.39 (slot)
- β: inverse temperature (softmax)

**Update rule (LLM generated):**

```text
Q_t = Q_{t−1} + α δ_Rt (1); G_t = G_{t−1} + α δ_Gt (2); δ_Rt = Reward_t − Q_{t−1} (3); δ_Gt = Generosity_t − G_{t−1} (4) (Supplemental Methods 'Computational Model', supplement mmc1.docx; equations are embedded images, read from the docx media)
```

**Social term (LLM generated):**

```text
GV = G × Pool (5); EV = w(GV) + (1 − w)Q (6), 'where w is a weighting parameter indicating how much participants rely on generosity values or reward values' (Supplemental Methods); softmax choice with β_Train (learning phase) and β_Test (test phase) (Eq. 7)
```

**Social parameter(s):** *w* (weighting parameter) — indicates the relative influence of trait generosity feedback versus monetary reward feedback on choice; higher values reflect greater reliance on social trait inference

**Social parameter, fitted value:** *w* = 0.57

### Model comparison

- [{"name": "Dual-signal RW with weighting parameter w", "family": "Rescorla-Wagner", "n_params": "unknown — at least 4 (α_reward, α_generosity, w, β)", "metric": "not specified in main text"}]
- Note: The paper references model validation from Hackel et al. (2015) and states "full model specification" is in Supplemental Methods. Only one model is described
- no formal model comparison is reported in the main text.

**Comparison metric:** Not reported in main text (model validated in prior work; supplement not accessible)

**Fitting method:** individual-level-fit (implied — separate *w* parameters fitted per participant)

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
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (behavioral study only)

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (Target framed as human vs slot machine (between-subjects Study 1, within-subjects Study 2); identical stimuli and feedback statistics)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults (M=35.69 (SD=10.85))

**Sample size:** N = 138 analyzed (70 human condition, 68 slot condition) from 170 recruited (68 female, 101 male, 1 nonbinary; mean age 35.69, SD 10.85); 32 excluded by a priori response criteria; online MTurk sample

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (Study 1; https://aspredicted.org/te25g.pdf) / Not reported (Study 2)

**Role of modeling:** outcome / biomarker (The w parameter was higher (more generosity-weighted) when learning about humans than about slot machines, in both the between- and within-subject manipulations.)

**Code / repository:** [https://osf.io/gxdeu/](https://osf.io/gxdeu/)

**Limitations (from the paper):**

- Within-subjects design in Study 2 may have led to carry-over effects from first block influencing second block
- generosity learning was not completely unique to social interactions — participants also encoded proportional outcomes from slots
- anthropomorphism may play a role in slot learning
- the mechanisms underlying why social contexts enhance trait learning remain unspecified (could be trait stability expectations, affective reactions to sharing, or other processes)
- individual/cultural differences in dispositional attribution could moderate effects.

**Future directions (from the paper):**

- Each of these possibilities are consistent with our broad conclusions, and it will be interesting to explore these and other mechanisms in future research regarding why generosity feedback reinforced choice more strongly in social interactions.
- Other dispositional inferences, such as a person's chronic goals or values, may offer a similar basis for learning
- moreover, such learning may depend on individual or cultural differences in the tendency to attribute behavior to stable internal causes.
- This finding raises the possibility that anthropomorphism might play a role in learning, as might relative reward encoding.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM — exact number of parameters and fitted values referenced in Supplemental Table S1 which is not accessible
- all_models_tested: MEDIUM — only one model described; paper references prior validation but no comparison models in main text
- model_comparison_metric: LOW — not reported in main text; supplement not accessible
- how_model_fit: MEDIUM — individual-level fitting implied but not explicitly stated in main text
- winning_model formula: MEDIUM — full specification stated to be in Supplemental Methods, not in main text

## Task figure

![Task figure](../task_figures/a9a3417e0682c84d6.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a9a3417e0682c84d6_s1` · [Open this study on the review website](../index.html#paper/hackel2020a)
