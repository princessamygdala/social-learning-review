# Saulin et al. (2024), Study 2 of 2

**Connected in bad times and in good times: Empathy induces stable social closeness**

Saulin, A., Ting, C.-C., Engelmann, J. B., & Hein, G. (2024). Connected in bad times and in good times: Empathy induces stable social closeness. *The Journal of Neuroscience*, *44*(23), e1108232024. https://doi.org/10.1523/JNEUROSCI.1108-23.2024

2024 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.1108-23.2024](https://doi.org/10.1523/JNEUROSCI.1108-23.2024) · [code/repository](http://mbb-team.github.io/VBA-toolbox/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](saulin2024a.md) · Study 2

Tags: preregistered, code available, behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Closeness acquired from a partner's costly helping grew while the help continued and then faded once it stopped, unlike closeness built through witnessing the partner's pain. Bonds formed through reciprocity are contingent on the other person's continued behavior, whereas empathy-based bonds are not.

**Research question (LLM generated):** Whether closeness that develops because a partner helps you at their own expense persists once the helping becomes rare, as closeness built through empathy does.

**Study focus (LLM generated):** Reciprocity learning / social closeness learning — investigating whether reciprocity-related social closeness (learned from partner helping behavior) shows the same resistance to extinction as empathy-related closeness.

**Task description:** Participants observed whether a partner ostensibly decided to sacrifice monetary reward to spare them from pain (help) or not, across acquisition (80% help) and extinction (20% help) blocks, rating emotion and closeness each trial.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other's helping behavior (social; other's action/decision) |
| Target (learns about) | Own felt social closeness to the other person (social; affective state toward other) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α |
| Y, fit to | self-report ratings (trial-by-trial social closeness ratings) |

## Computational level

**Players:** Single agent (participant), dyadic (female stranger confederate as helper); within-subject treatment vs control conditions.

**Agent constellation:** Dyadic-observation (Participant observes/learns about whether a confederate partner ostensibly sacrificed reward to spare them pain, following a scripted help/no-help probability schedule; no trial-by-trial reciprocal exchange back to the partner within the task.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Social exchange; Social affiliation and relational value; Reciprocity

**Agent goal:**

- Prediction: Predicting whether the partner will sacrifice money to help on the coming trial, the discrepancy from expectation driving the closeness update.
- Evaluation: Updating felt social closeness to the helping partner on each trial, rated on the same mannequin distance scale.

**Partner type:** human (Trained female confederates posing as naive participants, whose helping decisions were ostensible and experimenter-controlled (80% help in acquisition, 20% in extinction, 50% for the control partner).)

**Setting:** lab

**Stimuli:** Visual display of partner's ostensible decision screen and help/no-help outcome, continuous slider scales for emotion and closeness ratings.

**Keywords:** aIns, empathy, fMRI, IFG, reinforcement learning, social closeness, STS, TPJ

### Main results and effect sizes

- Reciprocity-related social closeness increased in acquisition but decayed in extinction (significant 3-way interaction condition x trial number x block: chi2=120.70, p<0.001)
- Treatment acquisition slope: beta=0.02, 95% CI=[0.01, 0.03]; treatment extinction slope: beta=-0.05, 95% CI=[-0.06, -0.04]
- Basic model and individual calibration model were equally likely to explain data (basic EP=0.54, individual calibration EP=0.38; basic EF=0.40, calibration EF=0.36)
- No recalibration advantage — reciprocity-related closeness does not resist extinction

**Effect sizes:**

- Condition x block interaction: beta=-1.130, SE=0.048; condition x trial number x block: beta=-0.530, SE=0.048

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (stranger/confederate) [social] |
| Source content | action/policy (decision to help or not help) [social] |
| Target type | other (stranger/confederate) [social] |
| Target content | state (felt social closeness to the other) [social] |

## Algorithmic level

**Winning model:** Basic Rescorla-Wagner model (1 learning rate alpha) — note: no clear single winner; basic model and individual calibration model were comparably supported.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate): single learning rate

**Update rule (LLM generated):**

```text
SocialCloseness_t = SocialCloseness_{t−1} + α × δ_t (Eq. 2); δ_t = R_t − SocialCloseness_{t−1} (Eq. 1) (Materials and Methods, 'Computational modeling', p. 6)
```

**Social term (LLM generated):**

```text
No separate social term: R_t = 1 when the partner decided to help (reinforced trial) and 0 when the partner decided not to help, and the learned quantity is closeness to that partner (Eq. 1, p. 6)
```

**Social parameter(s):** N/A — no social-specific parameter distinguished the winning model for reciprocity

### Model comparison

Same 3 models as empathy studies (basic, differential, individual calibration)

**Comparison metric:** LAME / Bayesian model selection (EP, EF)

**Fitting method:** individual-level-fit

**Fitted data:** self-report ratings (trial-by-trial social closeness ratings)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** experiment (acquisition-extinction paradigm manipulating empathy-reinforcement rate (80% acquisition vs 20% extinction; treatment vs 50% control condition; empathy vs reciprocity context))

**Field of study:** Neuroscience

**Method:** behavioral

**Population:** healthy adults

**Sample size:** N=27 (all female); age 23.07 (SD=3.35); 1 excluded from original recruitment

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (same OSF registration)

**Role of modeling:** mediator / correlate (The recalibration parameter ω was estimated separately per condition/block and differed by social context (empathy vs reciprocity) and by acquisition vs extinction block, and learning rate correlated with trait empathic concern, so parameters tracked the reinforcement manipulation and explained closeness formation/maintenance.)

**Code / repository:** [http://mbb-team.github.io/VBA-toolbox/](http://mbb-team.github.io/VBA-toolbox/)

**Limitations (from the paper):**

- The present findings may not directly translate to male participants. Future studies are required to show if our results generalize to male participants"
- "for reciprocity, different parameters may be optimal with respect to the formation and stability of social closeness. That said, future studies should test the longevity of reciprocity-related social closeness using a paradigm optimized for reciprocity.

**Future directions (from the paper):**

- The present findings may not directly translate to male participants. Future studies are required to show if our results generalize to male participants.
- For reciprocity, different parameters may be optimal with respect to the formation and stability of social closeness
- future studies should test the longevity of reciprocity-related social closeness using a paradigm optimized for reciprocity.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM — parameter mean fitted values not reported in main text, only in Extended Data figures
- omega individual values: MEDIUM — distribution shown in Extended Data Fig. 3-3 (not accessible)
- effect_size for some neural analyses: HIGH — directly reported with t-values and cluster sizes

## Task figure

![Task figure](../task_figures/ab0cb8b2ffd8b28e9.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ab0cb8b2ffd8b28e9_s2` · [Open this study on the review website](../index.html#paper/saulin2024b)
