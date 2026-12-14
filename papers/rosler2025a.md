# Rosler et al. (2025), Study 1 of 2

**Effects of moral stereotypes on the formation and persistence of group preferences**

Rosler, I. K., Kerber, I., & Amodio, D. M. (2025). Effects of moral stereotypes on the formation and persistence of group preferences. *Journal of Experimental Social Psychology, 119*, 104750. https://doi.org/10.1016/j.jesp.2025.104750

2025 · peer-reviewed journal · [DOI: 10.1016/j.jesp.2025.104750](https://doi.org/10.1016/j.jesp.2025.104750)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: Study 1 · [Study 2](rosler2025b.md)

Tags: preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Moral stereotypes acted as strong prior beliefs about group value and continued to steer choices after direct experience had shown the groups to be equally rewarding, whereas competence stereotypes washed out once experience accumulated. Moral information about a group is unusually resistant to correction by evidence.

**Research question (LLM generated):** Whether moral stereotypes about a group shape how information about individual members is learned and how durable the resulting preference is.

**Study focus (LLM generated):** Moral stereotype learning; how moral (vs. nonmoral/competence) stereotypes influence formation and persistence of group-based impression updating through social-interactive reinforcement learning.

**Task description:** Participants completed a probabilistic reward reinforcement learning task in which they chose between two players (one from each of two stereotyped groups) on each trial and received binary reward feedback (+1 or 0 points). Prior to the task, participants read moral or nonmoral (competence) group stereotype descriptions. Despite stereotypes, average reward rates were equated across groups. A test phase assessed persistence of learned preferences without feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (group members); reward feedback from chosen player indicating whether they shared a point. |
| Target (learns about) | Other (individual group members) and group (group-level value representations); reward value / behavioral tendencies of stereotyped group members. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_Pos, alpha_Neg, P (group prior), β |
| θ, social parameter | αPos |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (8 players across 2 groups; 4 per group with reward rates of 30%, 40%, 60%, 70%)

**Agent constellation:** Group

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Affective, moral and prosocial learning; Group attributes and stereotypes; Intergroup impression formation; Trait and impression learning; Moral learning

**Agent goal:**

- Prediction: Predicting which of the two players shown on a trial, one from Group A and one from Group B, will respond with a point (+1) rather than nothing (0).
- Inference: Forming an impression of each individual player's character from the group stereotype description (moral: trustworthy/honest/fair versus immoral/dishonest/unfair; nonmoral: competent/intelligent/ambitious versus incompetent/unintelligent) combined with their actual feedback.
- Evaluation: Updating the expected action value Q of choosing each player from the reward prediction error, with the winning model estimating a stereotype-biased initial prior and separate learning rates for the positively- and negatively-stereotyped group.
- Action / policy: Choosing which of the two displayed players to interact with on each of 160 training trials and in the no-feedback test phase.

**Partner type:** artificial (Players were avatars distinguished by hair, eye and clothing color, with reward rates fixed by the experimenters at 30/40/60/70%. Participants were told the avatars represented people who had decided whether to give or withhold points in a previous experiment, a framing the authors adopted to reduce deception while retaining control.)

**Setting:** online

**Stimuli:** Avatar images (varying hair color, eye color, clothing), text-based stereotype descriptions (moral or competence-related), binary reward feedback (+1 or 0 points)

**Keywords:** Moral, Stereotype, Learning, Computational, Prejudice

### Main results and effect sizes

- Main Results:
- Training phase (first 30 trials): Stereotype Valence x Stereotype Morality interaction on choice (d = -0.51, z = -2.21, p = .027)
- Moral condition stereotype valence effect on initial choices (d = 1.72)
- Nonmoral condition stereotype valence effect on initial choices (d = 1.27)
- Test phase: Stereotype Valence x Stereotype Morality interaction (d = -0.66, z = -2.94, p = .003)
- Test phase moral condition: significant stereotype valence effect (d = 0.50)
- Test phase nonmoral condition: no stereotype valence effect (d = 0.50, p = .923)
- Computational model: Stereotype-learning model (Model 4) best fit by AIC (Mdn AIC = 88.00 in Study 1)
- Prior parameter: stronger in moral (Mdn = 0.26) vs. nonmoral (Mdn = -0.01) condition (W = 415, p < .045)
- Learning rate: marginally higher in moral (Mdn = 0.317) vs. nonmoral (Mdn = 0.210) condition (t(134) = 1.98, p = .050)

**Effect sizes:**

- Main Results:
- Training phase (first 30 trials): Stereotype Valence x Stereotype Morality interaction on choice (d = -0.51, z = -2.21, p = .027)
- Moral condition stereotype valence effect on initial choices (d = 1.72)
- Nonmoral condition stereotype valence effect on initial choices (d = 1.27)
- Test phase: Stereotype Valence x Stereotype Morality interaction (d = -0.66, z = -2.94, p = .003)
- Test phase moral condition: significant stereotype valence effect (d = 0.50)
- Test phase nonmoral condition: no stereotype valence effect (d = 0.50, p = .923)
- Computational model: Stereotype-learning model (Model 4) best fit by AIC (Mdn AIC = 88.00 in Study 1)
- Prior parameter: stronger in moral (Mdn = 0.26) vs. nonmoral (Mdn = -0.01) condition (W = 415, p < .045)
- Learning rate: marginally higher in moral (Mdn = 0.317) vs. nonmoral (Mdn = 0.210) condition (t(134) = 1.98, p = .050)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (group members/players) [social] |
| Source content | outcome (reward feedback: +1 or 0 points) [non-social] |
| Target type | other (individual group members) / group (group-level value representations) [social] |
| Target content | state (mental state; expected reward value / trustworthiness implied by stereotype) [social] |

## Algorithmic level

**Winning model:** RW with group-based prior and separate group learning rates (Model 4: αPos, αNeg, P, β; 4 params)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- αPos [S]: learning rate for positively-stereotyped group members (Study 1 moralized Mdn = 0.13, non-moralized Mdn = 0.02)
- αNeg [S]: learning rate for negatively-stereotyped group members (Study 1 moralized Mdn = 0.16, non-moralized Mdn = 0.02)
- P [S]: group-based symmetrical prior (opposing initial values for positively vs. negatively stereotyped groups; Study 1 moralized Mdn = 0.26, non-moralized Mdn = -0.01)
- β: inverse temperature (Study 1 moralized Mdn = 0.19, non-moralized Mdn = 0.05)

**Update rule (LLM generated):**

```text
Q^{t+1}_{i, group} = Q^t_{i, group} + α_group (R_t − Q^t_{i, group}) (Results, Study 1, 'computational modeling'; Q_{i, group} = action value of selecting player i from a specific group, α_group = learning rate for that group)
```

**Social term (LLM generated):**

```text
Q^{t=0}_{positive} = P, and Q^{t=0}_{positive} = −P (as printed; the second is the negatively-stereotyped group: group-based symmetrical prior P, Results Study 1); α_group ∈ {α_Pos, α_Neg} by the chosen player's stereotyped group membership
```

**Social parameter(s):** P (prior) — group-based symmetrical prior reflecting initial stereotyped expectancy, set as +P for positively-stereotyped group and -P for negatively-stereotyped group. αPos and αNeg — separate group-based learning rates capturing group-level (rather than individual-level) updating of impressions.

**Social parameter, fitted value:** αPos = 0.13

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: Standard Q-learning | Rescorla-Wagner | 2 | AIC/BIC |
| Model 2: Q-learning + group prior | Rescorla-Wagner | 3 | AIC/BIC |
| Model 3: Q-learning + separate group LRs | Rescorla-Wagner | 3 | AIC/BIC |
| Model 4: Q-learning + group prior + separate group LRs (winning) | Rescorla-Wagner | 4 | AIC/BIC |
| Model 5: Q-learning + reward/loss LRs | Rescorla-Wagner | 3 | AIC/BIC |
| Model 6: Q-learning + reward/loss LRs + prior | Rescorla-Wagner | 4 | AIC/BIC |
| Model 7: Q-learning + group x reward/loss LRs | Rescorla-Wagner | 5 | AIC/BIC |
| Model 8: Q-learning + group x reward/loss LRs + prior | Rescorla-Wagner | 6 | AIC/BIC |
| Model 9: Q-learning + PE+/- LRs | Rescorla-Wagner | 3 | AIC/BIC |
| Model 10: Q-learning + group x reward/loss LRs + confirmation bias | Rescorla-Wagner | 6 | AIC/BIC |

**Comparison metric:** AIC, BIC

**Fitting method:** individual-level-fit (MLE, 50 random starting points per participant)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A — no neuroimaging

**Key regions:** N/A — no neuroimaging

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (stereotype content (moral vs nonmoral, between-subjects) and stereotype valence (positive vs negative, within-subjects) preceding a social reinforcement-learning task (two studies))

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** Study 1: N = 80 recruited, N = 69 after exclusions (Mage = 42.35, SDage = 13.67; 32 females, 37 males); US-based, online (CloudResearch)

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (Study 1: https://aspredicted.org/FYB_WPX)

**Role of modeling:** mediator / correlate (The stereotype-learning model fit better in the moral condition and yielded larger initial-prior parameters for moral than nonmoral stereotypes, explaining the more extreme initial expectancies and resistance to updating.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Stereotype descriptions may not reflect the complexity or specific characteristics associated with stereotypes for real groups in different cultures and societies
- the task procedure prioritized construct and internal validity, limiting ecological validity
- everyday interactions involve more nuance and complexity than the controlled task
- impressions formed through interaction incorporate other kinds of information beyond stereotypes and feedback
- task context of sharing points may be more relevant to moral than competence traits
- did not observe expected valence asymmetry effect, possibly due to dichotomous choice measure

**Future directions (from the paper):**

- Further research is needed to understand how instrumental learning interacts with these other sources of information to shape interaction-based impressions.
- These specific descriptions were designed to manipulate the moral content of stereotypes, and therefore they might not reflect the complexity or specific characteristics associated with stereotypes for real groups in different cultures and societies.
- Our prioritization of construct and internal validity limits the task's ecological validity, in that the nature of interactions with players was minimal... everyday interactions involve more nuance and complexity.
- These findings... suggest that efforts to reduce their effects may require targeting this moral content.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Task figure

![Task figure](../task_figures/a0af831aedaa9655c.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a0af831aedaa9655c_s1` · [Open this study on the review website](../index.html#paper/rosler2025a)
