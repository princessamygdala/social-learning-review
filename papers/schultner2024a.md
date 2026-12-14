# Schultner et al. (2024), Study 1 of 6

**Transmission of societal stereotypes to individual-level prejudice through instrumental learning**

Schultner, D. T., Stillerman, B. S., Lindström, B. R., Hackel, L. M., Hagen, D. R., Jostmann, N. B., & Amodio, D. M. (2024). Transmission of societal stereotypes to individual-level prejudice through instrumental learning. *Proceedings of the National Academy of Sciences*. In press.

2024 · peer-reviewed journal (in press) · [DOI: 10.1073/pnas.2414518121](https://doi.org/10.1073/pnas.2414518121) · [code/repository](https://osf.io/y5qvm/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](schultner2024b.md) · [Study 3](schultner2024c.md) · [Study 4](schultner2024d.md) · [Study 5](schultner2024e.md) · [Study 6](schultner2024f.md)

Tags: code available, online, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** A brief verbal description of a group shapes reinforcement learning about its individual members, so that people end up preferring members of the favorably described group even though the two groups behaved identically. Stereotypes act on learning itself by setting the starting expectations that experience is then read against.

**Research question (LLM generated):** Whether verbally communicated group stereotypes bias how people learn the reward value of individual group members whose actual behavior does not differ by group.

**Study focus (LLM generated):** Stereotype-biased instrumental (reward) learning about individual group members, in the laboratory

**Task description:** Participants read positive vs negative stereotype descriptions of two anonymous groups (A/B, counterbalanced) and then played a money-sharing game: 160 training trials choosing, within a 2 s deadline, between two of eight players (four per group) whose sharing rates were equated across groups, followed by a test phase without feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (group members); reward outcome from chosen player's sharing behavior. In observational studies: other (demonstrator's choices and outcomes). |
| Target (learns about) | Other/group; reward value of individual group members and group-level preferences (prejudice formation). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_Good, alpha_Bad, P (symmetric prior), β |
| θ, social parameter | alpha_Good |
| Y, fit to | choice behavior (test phase binary choices) |

## Computational level

**Players:** Single agent (participant), multi-target (8 players; 4 per group, 2 groups). In Studies 5 and 8: single agent (observer), yoked to single demonstrator.

**Agent constellation:** Group [medium confidence] (This single manifest row spans 8 experiments with two distinct designs: Experiments 1-4,6,7 have participants choosing between preset pairs of players drawn from a pool of 8 (4 per group, 2 groups) with fixed sharing rates -- multi-target, no network/hierarchy, coded Group; Experiments 5 and 8 instead have a single observer passively watching a single prior demonstrator's interactions, which alone would be Dyadic-observation. Coded as Group for the dominant/majority design across experiments, since the manifest provides only one study_id for the whole paper; flagging that Studies 5/8 differ.)

**Topic (LLM generated):** Groups, identity and social structure; Advice, instruction and communicated information; Mentalizing and social inference; Group attributes and stereotypes; Prejudice and intergroup bias; Intergroup impression formation; Instruction and teaching; Social cue integration; Trait and impression learning

**Agent goal:**

- Prediction: Predicting whether the chosen player will share a point (+1) or not (0) on the current trial.
- Evaluation: Updating a reward value (Q-value) for each of the eight individual players, and an initial group-level expectancy set by the stereotype description, from +1/0 sharing feedback.
- Action / policy: Choosing which of the two presented players (one from each group) to interact with on each trial, under a 2 s deadline, to maximize points; test-phase choices between all novel cross-group pairs are the readout.

**Partner type:** artificial (Eight avatar 'players', four per group, presented as prior human participants whose sharing decisions generated the feedback, but in fact scripted with fixed reward probabilities (70/60/40/30%).)

**Setting:** lab

**Stimuli:** Avatars with group color cues (blue/green clothing, hair shade), textual stereotype descriptions, binary reward feedback (+1 or 0 points)

**Keywords:** stereotypes, prejudice, learning, instrumental, computational

### Main results and effect sizes

- Main Results:
- Group stereotype influenced test-phase choices (B = 0.52, SE = 0.06, Wald z = 9.33); reward rate also significant (B = 2.68, SE = 0.19, Wald z = 14.43)

**Effect sizes:**

- Main Results:
- Group stereotype influenced test-phase choices (B = 0.52, SE = 0.06, Wald z = 9.33); reward rate also significant (B = 2.68, SE = 0.19, Wald z = 14.43)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (group members / players from stereotyped groups) [social] |
| Source content | outcome (reward feedback; points shared or not shared) [non-social] |
| Target type | other (individual group members) / group (positively vs. negatively stereotyped groups) [social] |
| Target content | stimulus (reward value / preference for group members) [social] |

## Algorithmic level

**Winning model:** Stereotype-learning model (SI model 5): Q-learning / Rescorla-Wagner, Q_i(t+1)=Q_i(t)+alpha_group(R_t-Q_i(t)), with a symmetric group prior P (-100<=P<=100; Q0_good=+P, Q0_bad=-P) and separate group learning rates alpha_good and alpha_bad, plus softmax beta; 4 free parameters. Lowest summed AIC in Experiments 1, 2, 4, 6, 7 (Exp 3 marginally favored model 7 with valence-specific rates; exceedance probability of model 5 = 1 across experiments). Fitted by MLE (Nelder-Mead, 60 random starts) to test-phase choices.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (with stereotype-biased priors and group-specific learning rates)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_Good [S]: Learning rate for positively-stereotyped group (0 <= alpha <= 1). Mean fitted value not reported.
- alpha_Bad [S]: Learning rate for negatively-stereotyped group (0 <= alpha <= 1). Mean fitted value not reported.
- P [S]: Symmetric prior parameter for group-based initial expectations (-100 <= P <= 100). Sets Q_init_Good = +logit(P), Q_init_Bad = -logit(P). Mean fitted value not reported.
- beta: Softmax inverse temperature (0.01 < beta <= 100). Mean fitted value not reported.

**Update rule (LLM generated):**

$$
Q_{t+1}^{i,group} = Q_t^{i,group} + \alpha _{group} (R_t - Q_t^{i,group})
$$

**Social term (LLM generated):**

```text
Q_{t=0}^{Good} = prior, Q_{t=0}^{Bad} = −prior (symmetric prior parameter P, −100 ≤ P ≤ 100; Materials and Methods p. 7 and SI Appendix p. 28) and group-specific learning rates α_group in Q_{t+1}^{i, group} = Q_t^{i, group} + α_group (R_t − Q_t^{i, group}) (Materials and Methods p. 7; SI p. 29 'the learning rate, α, might differ between groups')
```

**Social parameter(s):** P (stereotype-based prior; sets divergent initial expectations for positively vs. negatively stereotyped groups); alpha_Good and alpha_Bad (group-specific learning rates reflecting differential updating from members of stereotyped groups).

**Social parameter, fitted value:** alpha_Good

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Unbiased learning (Model 1) | Q-learning | 2 | AIC |
| Stereotype-only (Model 2) | Biased prior, no learning | 2 | AIC |
| Stereotype-individuation / Bookkeeping (Model 3) | Q-learning + prior | 3 | AIC |
| Group-learning (Model 4) | Q-learning, 2 LRs | 3 | AIC |
| Stereotype-learning (Model 5) [WINNING] | Q-learning, 2 LRs + prior | 4 | AIC |
| Gain/loss group-learning (Model 6) | Q-learning, 4 LRs | 5 | AIC |
| Stereotype gain/loss group-learning (Model 7) | Q-learning, 4 LRs + prior | 6 | AIC |
| Bayesian biased prior (Model 9) | Beta-binomial Bayesian | 3 | AIC (Studies 1-3 only) |
| Bayesian confirmation bias (Model 10) | Beta-binomial Bayesian + confirmation bias | 4 | AIC (Studies 1-3 only) |

**Comparison metric:** AIC (sum across participants); also random-effects linear mixed model comparing AIC across models and experiments; Bayesian model comparison (exceedance probability).

**Fitting method:** individual-level-fit (MLE with Nelder-Mead optimization, 60 random start values per participant)

**Fitted data:** choice behavior (test phase binary choices)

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
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (group stereotype description (positive vs negative societal stereotypes for Group A vs B) with equated actual sharing rates; plus instruction/observation manipulations across studies)

**Field of study:** Behavioral economics / Economics

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N=61 analyzed (lab, University of Amsterdam; 45 women, 16 men; M_age=21.56, SD=5.20). Not preregistered.

**Publication type:** peer-reviewed journal (in press)

**Preregistered:** No

**Role of modeling:** mediator / correlate (Stereotype valence produced divergent group priors (lower initial expectancy for the negatively stereotyped group) and insufficient/asymmetric updating (group-specific learning rates); these parameter estimates regressed onto and mediated the group-based choice bias.)

**Code / repository:** [https://osf.io/y5qvm/](https://osf.io/y5qvm/)

**Limitations (from the paper):**

- Not explicitly discussed in a dedicated limitations section. The authors acknowledge: the task involves artificial groups rather than real social categories
- the stereotype manipulation is explicit and may differ from implicit societal transmission
- the sharing game is a simplified social interaction
- individual differences in stereotype endorsement or egalitarian motivation were not measured as moderators.

**Future directions (from the paper):**

- By illuminating the processes through which explicit societal messages may induce personal bias in the individual, these results may inform approaches to reducing their impact.
- These findings illustrate how computational modeling may be used fruitfully to investigate mechanisms of social cognition and their interplay with features of society.
- Although the importance of considering both individual and societal aspects of intergroup bias is well recognized, few studies have examined the psychological pathways through which they interact.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM confidence — parameter ranges specified but no mean fitted values reported
- doi: LOW confidence — not provided in the preprint text
- limitations_reported: MEDIUM confidence — no dedicated limitations section; inferred from discussion text
- wc_guidelines rule 8 (validate winning model): MEDIUM confidence — visual overlay of model estimates on data shown but unclear if formal posterior predictive check was conducted

## Task figure

![Task figure](../task_figures/a77cf800f1d2cd07a.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a77cf800f1d2cd07a_s1` · [Open this study on the review website](../index.html#paper/schultner2024a)
