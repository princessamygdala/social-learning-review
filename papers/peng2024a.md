# Peng et al. (2024)

**The influence of social feedback on reward learning in the Iowa gambling task**

Peng, M., Duan, Q., Yang, X., Tang, R., Zhang, L., Zhang, H., & Li, X. (2024). The influence of social feedback on reward learning in the Iowa gambling task. *Frontiers in Psychology*, *15*, 1292808.

2024 · peer-reviewed journal · [DOI: 10.3389/fpsyg.2024.1292808](https://doi.org/10.3389/fpsyg.2024.1292808)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Adding social evaluation to a nonsocial learning task changed what participants weighted rather than simply motivating them: they relied less on their own trial-by-trial gains and losses and more on repeating previous choices, most clearly when the evaluator was presented as an expert giving informative feedback. Being watched and judged is not a neutral overlay on reward learning.

**Research question (LLM generated):** Whether approval or disapproval from a peer, and that peer's apparent expertise, changes how people learn which options are rewarding.

**Study focus (LLM generated):** social feedback on reward learning; social learning strategies

**Task description:** Participants completed a modified Iowa Gambling Task (120 trials), choosing among four decks yielding monetary gains/losses. In social feedback conditions, after each monetary outcome, participants received approval (thumbs up) or disapproval (thumbs down) from a fictitious online peer whose identity (novice/expert) and feedback type (random/effective) were manipulated between subjects.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (fictitious peer's approval/disapproval) + self (own monetary gain/loss outcomes) |
| Target (learns about) | World; deck reward contingencies (which decks are good vs. bad) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | A_rew, A_pun, K, beta_F, beta_P |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), single target (fictitious computer-simulated peer); 5 between-subjects groups (1 non-social, 4 social: novice-random, novice-effective, expert-random, expert-effective)

**Agent constellation:** Dyadic-interactive (Participant receives fixed, pre-programmed thumbs up/down feedback each trial from a single fictitious online peer (novice/expert, random/effective); the peer's feedback is not reactive to the learner's actual behavior, so this is passive one-way observation of a single partner rather than live exchange.)

**Topic (LLM generated):** Advice, instruction and communicated information; Evaluative feedback from an agent; Source credibility and expertise; Social cue integration

**Agent goal:**

- Evaluation: Learning the expected value of each of the four decks (good decks C/D vs bad decks A/B) by combining own monetary gains and losses with the peer's approval or disapproval of each choice.
- Action / policy: Choosing which of four decks to draw from on each of 120 trials, including win-stay/lose-shift and perseverance tendencies captured by the Outcome-Representation Learning model.

**Partner type:** artificial (Participants were told they were collaborating with an anonymous online partner sharing their screen; the partner was in fact simulated by a computer program that generated the approval/disapproval feedback.)

**Setting:** lab

**Stimuli:** Four card decks (labeled D, F, J, K); monetary gain/loss outcomes; thumbs up/down pictures as social feedback

**Keywords:** social feedback, reward learning, Iowa gambling task, computational model, feedback type, identity

### Main results and effect sizes

- Significant block effect on chosen rate of good decks in non-social group (F(3,111) = 15.31, p < .001, $\eta_p^2$ = 0.29)
- In social feedback: significant main effect of identity (F(1,149) = 4.18, p = .043, $\eta_p^2$ = 0.03) and feedback type (F(1,149) = 11.73, p < .001, $\eta_p^2$ = 0.07) on chosen rate of good decks
- ORL model best fit across all 5 groups (lowest LOOIC)
- All four social feedback groups had lower \$A_{rew}\$ and \$A_{pun}\$ than non-social group (HDIs away from zero)
- Expert-effective group had significantly higher K ($\eta_p^2$ = 0.43 for identity x type interaction), $\beta_F$ ($\eta_p^2$ = 0.04), and $\beta_P$ ($\eta_p^2$ = 0.04) than expert-random and non-social groups
- \$A_{rew}\$: significant identity x type interaction (F(1,153) = 65.89, p < .001, $\eta_p^2$ = 0.31)
- \$A_{pun}\$: significant main effect of identity (F(1,153) = 8.87, p = .003, $\eta_p^2$ = 0.06)

**Effect sizes:**

- Block effect on good deck ratio (non-social): $\eta_p^2$ = 0.29
- Identity main effect on good deck ratio: $\eta_p^2$ = 0.03
- Feedback type main effect on good deck ratio: $\eta_p^2$ = 0.07
- Block effect on good deck ratio (social): $\eta_p^2$ = 0.12
- Identity x type interaction on \$A_{rew}\$: $\eta_p^2$ = 0.31; novice vs expert in effective: $\eta_p^2$ = 0.46
- Identity main effect on \$A_{pun}\$: $\eta_p^2$ = 0.06
- Identity x type interaction on K: $\eta_p^2$ = 0.43; expert effective > random: $\eta_p^2$ = 0.39
- Feedback type main effect on $\beta_F$: $\eta_p^2$ = 0.04; identity x type on $\beta_F$: $\eta_p^2$ = 0.04
- Identity x type interaction on $\beta_P$: $\eta_p^2$ = 0.04; expert effective > random: $\eta_p^2$ = 0.07

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (fictitious online peer — novice or expert) [social] |
| Source content | outcomes (thumbs up/down approval/disapproval) [social] |
| Target type | world (deck reward contingencies) [non-social] |
| Target content | stimulus (which decks are good vs. bad) [non-social] |

## Algorithmic level

**Winning model:** ORL (5 params: \$A_{rew}\$, \$A_{pun}\$, K, $\beta_F$, $\beta_P$)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning; outcome-representation learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- \$A_{rew}\$ (0 < \$A_{rew}\$ < 1): learning rate for reward (positive) outcomes. Expert-effective: 0.15 +/- 0.10; expert-random: 0.27 +/- 0.07; novice-effective: 0.35 +/- 0.06; novice-random: 0.27 +/- 0.08
- \$A_{pun}\$ (0 < \$A_{pun}\$ < 1): learning rate for punishment (negative) outcomes. Expert-effective: 0.18 +/- 0.12; expert-random: 0.13 +/- 0.08; novice-effective: 0.24 +/- 0.19; novice-random: 0.21 +/- 0.15
- K: decay/forgetfulness parameter (higher = more recent options considered). Expert-effective: 2.45 +/- 0.47; expert-random: 0.95 +/- 0.35; novice-effective: 0.73 +/- 0.37; novice-random: 0.54 +/- 0.36
- $\beta_F$ ($-\infty$ < $\beta_F$ < $+\infty$): weight of outcome frequency on value. Expert-effective: 2.04 +/- 0.64; expert-random: 1.39 +/- 0.92; novice-effective: 1.72 +/- 0.85; novice-random: 1.69 +/- 0.84
- $\beta_P$ ($-\infty$ < $\beta_P$ < $+\infty$): deck perseverance weight. Expert-effective: 7.03 +/- 11.95; expert-random: 0.36 +/- 4.06; novice-effective: -0.49 +/- 2.20; novice-random: -0.84 +/- 2.44

**Update rule (LLM generated):**

$$
EV_j(t+1) = EV_j(t) + A_{rew}\cdot (x(t) - EV_j(t)), x(t) \geq  0; EV_j(t) + A_{pun}\cdot (x(t) - EV_j(t)), x(t) < 0
$$

**Social parameter(s):** None explicitly social -- the model was fit to monetary outcomes only and does not incorporate social feedback as a parameter. Social feedback effects are inferred by comparing parameter values across groups. The authors note this as a limitation.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| PVL-Delta | Prospect Valence Learning (RW delta rule) | 4 | LOOIC |
| VPP (Value-Plus-Perseverance) | PVL + perseverance | 8 | LOOIC |
| ORL (Outcome-Representation Learning) [winning] | RW + outcome frequency + perseverance | 5 | LOOIC |

**Comparison metric:** LOOIC (Leave-One-Out Information Criterion)

**Fitting method:** group-level-fit (hierarchical Bayesian modeling via hBayesDM package, 20,000 iterations)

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

N/A -- no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (social feedback provider identity (novice/expert) x feedback type (random/effective) vs non-social control; participants randomized into 5 groups)

**Field of study:** Psychology

**Method:** behavioral

**Population:** healthy adults (M=20.6)

**Sample size:** N=192 total (39 non-social [25F, mean age 20.6 +/- 2.6]; 153 social [109F, mean age 20.1 +/- 2.1] divided into 4 groups: novice-random, novice-effective, expert-random, expert-effective)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (ORL parameters were fit per group and compared across the manipulated feedback conditions: the four social groups showed lower A_rew/A_pun than the non-social group, and the expert-effective group showed higher K, betaF and betaP.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The ORL model did not incorporate social feedback
- future research could design models incorporating social feedback to reveal how people integrate them
- the ratio of positive/negative feedback was 80:20 in all social groups but actual positive feedback rate differed between effective and random groups due to task performance
- pseudo-social feedback was constant throughout the experiment, potentially limiting credibility
- sex ratio was unbalanced with more women than men
- the study did not consider subjective feelings or individual differences.

**Future directions (from the paper):**

- Future research could design various models that incorporate social feedback to reveal how people integrate social and economic feedback.
- Further studies could use models to establish the behavior pattern of feedback that simulates real feedback, or explore the real two-person task scenario to update parameters within a one-person computational model.
- It remains possible that social feedback in a different learning task or under varied social feedback conditions could accelerate learning.
- Future experiments should therefore include the measurement of subjective feelings such as subjective engagement and trust in peers, as well as individual characteristics.
- The sex ratio of the participants was unbalanced, with more women than men, thus it was not possible to investigate whether gender had an effect on learning differences.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- social_param (MEDIUM): No explicitly social parameter in the model; social effects inferred from between-group comparisons only
- non-social group sample size (MEDIUM): N=39 vs. N~38 per social subgroup -- not explicitly flagged by authors but limits power for between-group comparisons
- model_params (HIGH): mean +/- SD reported in Table 4 for social groups; non-social group parameter values not reported in a comparable table (only HDI differences)

---

Study ID `a0241e9efa127ca2c_s1` · [Open this study on the review website](../index.html#paper/peng2024a)
