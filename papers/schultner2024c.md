# Schultner et al. (2024), Study 3 of 6

**Transmission of societal stereotypes to individual-level prejudice through instrumental learning**

Schultner, D. T., Stillerman, B. S., Lindström, B. R., Hackel, L. M., Hagen, D. R., Jostmann, N. B., & Amodio, D. M. (2024). Transmission of societal stereotypes to individual-level prejudice through instrumental learning. *Proceedings of the National Academy of Sciences*. In press.

2024 · peer-reviewed journal (in press) · [DOI: 10.1073/pnas.2414518121](https://doi.org/10.1073/pnas.2414518121) · [code/repository](https://osf.io/y5qvm/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](schultner2024a.md) · [Study 2](schultner2024b.md) · Study 3 · [Study 4](schultner2024d.md) · [Study 5](schultner2024e.md) · [Study 6](schultner2024f.md)

Tags: code available, online, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The bias appeared again in the speeded learning task but did not transfer to the slower trust decision, which was driven by the partners' actual behavior. This suggests that stereotype effects operate on rapid, learning-driven evaluations and can be bypassed when people have time and a clear basis to judge individuals on their record.

**Research question (LLM generated):** Whether stereotype-biased learning about individual group members carries over into a deliberate, unspeeded decision to trust those individuals with money.

**Study focus (LLM generated):** Stereotype-biased instrumental learning, with a post-task trust game testing whether the bias reaches explicit decisions

**Task description:** Participants read positive vs negative stereotype descriptions of two anonymous groups (A/B, counterbalanced) and then played a money-sharing game: 160 training trials choosing, within a 2 s deadline, between two of eight players (four per group) whose sharing rates were equated across groups, followed by a test phase without feedback. After the main task participants also played a single-round trust game with each player, with 10 options per round and unlimited decision time.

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

**Agent constellation:** Group

**Topic (LLM generated):** Groups, identity and social structure; Advice, instruction and communicated information; Mentalizing and social inference; Group attributes and stereotypes; Prejudice and intergroup bias; Intergroup impression formation; Instruction and teaching; Social cue integration; Trait and impression learning; Trust and trustworthiness

**Agent goal:**

- Prediction: Predicting whether the chosen player will share on the current trial.
- Inference: Explicitly judging how trustworthy each player is: estimating 'how many times out of a hundred would this player share with you' and deciding how many of 20 points to entrust to each player as a trustee, with unlimited deliberation time.
- Evaluation: Updating reward values for each individual player from +1/0 feedback, starting from stereotype-set group priors.
- Action / policy: Choosing which of two cross-group players to interact with on each trial under a 2 s deadline.

**Partner type:** artificial (Eight scripted avatar players with fixed sharing rates, framed as prior participants and also as trustees in the post-task trust game.)

**Setting:** online

**Stimuli:** Avatars with group color cues (blue/green clothing, hair shade), textual stereotype descriptions, binary reward feedback (+1 or 0 points)

**Keywords:** stereotypes, prejudice, learning, instrumental, computational

### Main results and effect sizes

- Main Results:
- Group effect replicated (B = 0.48, SE = 0.05, Wald z = 9.58); stereotype effect independent of subjective reward perception (B = 0.21, SE = 0.05, t = 3.97); trust game showed NO group bias (B = 0.63, SE = 0.42, t = 1.48), only actual reward rates (B = 5.87, SE = 1.34, t(693) = 4.38, 95% CI [3.24, 8.50])

**Effect sizes:**

- Main Results:
- Group effect replicated (B = 0.48, SE = 0.05, Wald z = 9.58); stereotype effect independent of subjective reward perception (B = 0.21, SE = 0.05, t = 3.97); trust game showed NO group bias (B = 0.63, SE = 0.42, t = 1.48), only actual reward rates (B = 5.87, SE = 1.34, t(693) = 4.38, 95% CI [3.24, 8.50])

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

**Field of study:** Behavioral economics / Economics

**Method:** online / behavioral

**Population:** healthy adults

**Sample size:** N=87 of 158 recruited (MTurk; 44 men, 36 women reported). Not preregistered.

**Publication type:** peer-reviewed journal (in press)

**Preregistered:** No

**Code / repository:** [https://osf.io/y5qvm/](https://osf.io/y5qvm/)

**Limitations (from the paper):**

- Not explicitly discussed in a dedicated limitations section. The authors acknowledge: the task involves artificial groups rather than real social categories
- the stereotype manipulation is explicit and may differ from implicit societal transmission
- the sharing game is a simplified social interaction
- individual differences in stereotype endorsement or egalitarian motivation were not measured as moderators.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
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

Study ID `a77cf800f1d2cd07a_s3` · [Open this study on the review website](../index.html#paper/schultner2024c)
