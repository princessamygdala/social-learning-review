# Rosler et al. (2025), Study 2 of 2

**Effects of moral stereotypes on the formation and persistence of group preferences**

Rosler, I. K., Kerber, I., & Amodio, D. M. (2025). Effects of moral stereotypes on the formation and persistence of group preferences. *Journal of Experimental Social Psychology, 119*, 104750. https://doi.org/10.1016/j.jesp.2025.104750

2025 · peer-reviewed journal · [DOI: 10.1016/j.jesp.2025.104750](https://doi.org/10.1016/j.jesp.2025.104750)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](rosler2025a.md) · Study 2

Tags: preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The persistence of morally grounded group preferences replicated and extended to group members never encountered, while judgments of the specific individuals who had been played with were not similarly biased. What is learned therefore attaches to the group category rather than to the particular people, which is how a stereotype survives disconfirming experience with individuals.

**Research question (LLM generated):** Whether preferences formed under moral stereotypes generalize to unfamiliar members of the same group and to judgments outside the reward task.

**Study focus (LLM generated):** Moral stereotype learning; replication of Study 1 with additional test of generalization to novel group members and non-economic social judgments.

**Task description:** Identical to Study 1: participants chose between players from two stereotyped groups in a probabilistic reward task. Additionally, participants completed post-task ratings of familiar players (likeability, willingness to work together, hiring likelihood, helping likelihood) and novel group members on the same measures.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (group members); reward feedback from chosen player. |
| Target (learns about) | Other (individual group members) and group (group-level value representations including novel members); reward value / behavioral tendencies of stereotyped group members. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_Pos, alpha_Neg, P (group prior), β |
| θ, social parameter | αPos |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (8 players across 2 groups; 4 per group; plus 2 novel group members in post-task)

**Agent constellation:** Group (Identical task structure to Study 1 (8 players across 2 groups), plus post-task ratings of familiar and 2 novel group members; core learning task is still multi-partner/group exposure.)

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Affective, moral and prosocial learning; Group attributes and stereotypes; Intergroup impression formation; Trait and impression learning; Moral learning

**Agent goal:**

- Prediction: Predicting which of the two players shown on a trial will share a point.
- Inference: Inferring individual players' character and social desirability, measured after the task as likeability, willingness to work together, hiring likelihood and helping likelihood, both for the players encountered and for two novel members of each group.
- Evaluation: Updating each player's expected action value from +1/0 reward feedback under a group-biased prior and group-specific learning rates.
- Action / policy: Choosing which of the two displayed players to interact with across the 160-trial training phase and the test phase.

**Partner type:** artificial (Same avatar players with experimenter-fixed reward rates, framed as people who had given or withheld points in a previous experiment; the two novel group members were not depicted by avatars and were referred to only as 'another member of Group A/B'.)

**Setting:** online

**Stimuli:** Avatar images, text-based stereotype descriptions (moral or competence-related), binary reward feedback, post-task Likert rating scales

**Keywords:** Moral, Stereotype, Learning, Computational, Prejudice

### Main results and effect sizes

- Main Results:
- Training phase (first 30 trials): Stereotype Valence x Morality interaction (d = -0.60, z = -3.12, p = .002)
- Moral condition valence effect on initial choices (d = 1.72)
- Nonmoral condition valence effect on initial choices (d = 0.52)
- Test phase: Stereotype Valence x Morality interaction (d = -0.48, z = -2.84, p = .004)
- Test phase moral condition: significant valence effect (d = 0.89)
- Test phase nonmoral condition: no valence effect (d = -0.07, p = .545)
- Post-task ratings of familiar players: Valence x Morality interaction not significant (d = -0.13, p = .474)
- Post-task ratings of novel group members: Valence x Morality interaction significant (d = -0.55, t = -3.01, p = .003)
- Novel members moral condition: significant valence effect (d = 1.53)
- Novel members nonmoral condition: nonsignificant valence effect (d = 0.50, p = .074)
- Test phase group preference predicts novel member preferences (d = 0.54, B = 1.38, p = .004)
- Computational model: Model 4 best fit (Mdn AIC moral = 80.99, nonmoral = 91.25)
- Prior parameter: larger for moral (Mdn = 0.13) vs. nonmoral (Mdn = -0.01) (W = 1227, p = .006)

**Effect sizes:**

- Main Results:
- Training phase (first 30 trials): Stereotype Valence x Morality interaction (d = -0.60, z = -3.12, p = .002)
- Moral condition valence effect on initial choices (d = 1.72)
- Nonmoral condition valence effect on initial choices (d = 0.52)
- Test phase: Stereotype Valence x Morality interaction (d = -0.48, z = -2.84, p = .004)
- Test phase moral condition: significant valence effect (d = 0.89)
- Test phase nonmoral condition: no valence effect (d = -0.07, p = .545)
- Post-task ratings of familiar players: Valence x Morality interaction not significant (d = -0.13, p = .474)
- Post-task ratings of novel group members: Valence x Morality interaction significant (d = -0.55, t = -3.01, p = .003)
- Novel members moral condition: significant valence effect (d = 1.53)
- Novel members nonmoral condition: nonsignificant valence effect (d = 0.50, p = .074)
- Test phase group preference predicts novel member preferences (d = 0.54, B = 1.38, p = .004)
- Computational model: Model 4 best fit (Mdn AIC moral = 80.99, nonmoral = 91.25)
- Prior parameter: larger for moral (Mdn = 0.13) vs. nonmoral (Mdn = -0.01) (W = 1227, p = .006)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (group members/players) [social] |
| Source content | outcome (reward feedback: +1 or 0 points) [non-social] |
| Target type | other (individual group members) / group (group-level value representations, including novel members) [social] |
| Target content | state (mental state; expected reward value / trustworthiness implied by stereotype) [social] |

## Algorithmic level

**Winning model:** RW with group-based prior and separate group learning rates (Model 4: αPos, αNeg, P, β; 4 params) — same as Study 1

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- αPos [S]: learning rate for positively-stereotyped group (Study 2 moralized Mdn = 0.07, non-moralized Mdn = 0.01)
- αNeg [S]: learning rate for negatively-stereotyped group (Study 2 moralized Mdn = 0.07, non-moralized Mdn = 0.05)
- P [S]: group-based symmetrical prior (Study 2 moralized Mdn = 0.13, non-moralized Mdn = -0.01)
- β: inverse temperature (Study 2 moralized Mdn = 0.19, non-moralized Mdn = 0.14)

**Update rule (LLM generated):**

```text
Q^{t+1}_{i, group} = Q^t_{i, group} + α_group (R_t − Q^t_{i, group}) (Results, Study 1; same Model 4 applied in Study 2, Table S1/S2)
```

**Social term (LLM generated):**

```text
Q^{t=0}_{positive} = P, and Q^{t=0}_{positive} = −P (as printed; group-based symmetrical prior); α_group ∈ {α_Pos, α_Neg}
```

**Social parameter(s):** Same as Study 1: P (prior), αPos, αNeg.

**Social parameter, fitted value:** αPos = 0.07

### Model comparison

- Same 10 models as Study 1 (see above)
- additionally includes Model 11 in Table S2 (likely the confirmation bias variant with additional parameters, 2 participants excluded for boundary issues)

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

## Study methodology, limitations and future directions

**Study design:** experiment (stereotype content (moral vs nonmoral, between-subjects) and stereotype valence (positive vs negative, within-subjects) preceding a social reinforcement-learning task (two studies))

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** Study 2: N = 148 recruited, N = 118 after exclusions (Mage = 41.14, SDage = 11.76; 46 females, 65 males, 7 other); US-based, online (CloudResearch)

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (Study 2: https://aspredicted.org/PRG_VEX)

**Role of modeling:** mediator / correlate (The stereotype-learning model fit better in the moral condition and yielded larger initial-prior parameters for moral than nonmoral stereotypes, explaining the more extreme initial expectancies and resistance to updating.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Same as Study 1 (see above).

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
| Algorithmic | parametric; target |
| Neural | no imaging |

## Task figure

![Task figure](../task_figures/a0af831aedaa9655c.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a0af831aedaa9655c_s2` · [Open this study on the review website](../index.html#paper/rosler2025b)
