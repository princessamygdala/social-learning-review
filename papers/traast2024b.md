# Traast et al. (2024), Study 2 of 2

**Race effects on impression formation in social interaction: An instrumental learning account**

Traast, I. J., Schultner, D. T., Doosje, B., & Amodio, D. M. (2024). Race effects on impression formation in social interaction: An instrumental learning account. *Journal of Experimental Psychology: General*, *153*(12), 2985–3001. https://doi.org/10.1037/xge0001523

2024 · peer-reviewed journal · [DOI: 10.1037/xge0001523](https://doi.org/10.1037/xge0001523) · [code/repository](https://osf.io/rnjgh)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: [Study 1](traast2024a.md) · Study 2

Tags: preregistered, code available, online, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Race entered social reinforcement learning mainly as a prior expectation about who would be rewarding rather than as a difference in how feedback was used or in how rewarding partners were perceived to be. The bias appeared in participants who reported more explicit prejudice and less internal motivation to control it, was not predicted by an implicit measure, and coexisted with self-reported liking that favored the very partners chosen less often.

**Research question (LLM generated):** Whether the race of an interaction partner biases what people learn from that partner's sharing behavior, and which form of prejudice predicts any bias.

**Study focus (LLM generated):** Replication and extension of Study 1: race effects on instrumental social learning, with additional measures of implicit prejudice (IAT), explicit prejudice (feeling thermometer), and player liking

**Task description:** Same social reinforcement learning task as Study 1. White American participants chose between paired Black and White fictitious players and received binary sharing feedback, then completed a test phase without feedback, followed by IAT, perceived reward ratings, player liking ratings, feeling thermometers, and IMS/EMS.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (Black and White players); reward outcome (sharing feedback) |
| Target (learns about) | other (Black and White players); reward value / cooperativeness |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | P (group-based prior), alpha_white, alpha_black, β |
| θ, social parameter | P |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (8 fictitious players; 4 Black, 4 White)

**Agent constellation:** Group (Same task structure as Study 1 (replication), with 8 fictitious players.)

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Prejudice and intergroup bias; Intergroup impression formation; Trait and impression learning

**Agent goal:**

- Prediction: Predicting whether each Black or White player will share on the coming trial.
- Evaluation: Updating a reward value for each player from race-specific priors at race-specific learning rates, and separately reporting liking and perceived sharing rate for each player.
- Action / policy: Choosing which player of each cross-race pair to interact with during training and test.

**Partner type:** artificial (Identical fictitious Black and White players with fixed probabilistic sharing rates, as in Study 1.)

**Setting:** online

**Stimuli:** Face photographs from Chicago Face Database (smiling), binary monetary feedback (shared: +1 / shared: 0)

**Keywords:** prejudice, reinforcement, learning, social, computational

### Main results and effect sizes

- Main Results:
- White players chosen more than Black players (OR = 4.33, 95% CI [1.17, 16.06])
- Reward rate effect on choice (OR = 38.41, 95% CI [22.02, 66.99])
- Race x IMS interaction marginally significant (OR = 0.85, 95% CI [0.72, 1.01], p = .058)
- Low-IMS: pro-White choice bias (β = .53, p = .015); high-IMS: no race effect (β = −.05, n.s.)
- Race x Explicit Prejudice interaction significant (OR = 1.03, 95% CI [1.01, 1.05])
- High-prejudice participants: pro-White bias (β = .88); low-prejudice: no race effect (β = −.27, n.s.)
- Explicit prejudice fully mediated IMS effect on choice bias (indirect effect: β = −.012, 95% CI [−0.03, 0.00], p = .044)
- IAT did not moderate race effect on choice (Race x IAT: OR = 1.60, n.s.)
- No race effect on perceived reward rates (β = 1.83, n.s.)
- Self-reported liking higher for Black than White players on average (β = −10.67, 95% CI [−20.03, −1.30])
- Best-fitting model: group-based prior + learning (AIC = 94.33 vs. group-based prior AIC = 98.62, ΔAIC = 6.60; group-based learning AIC = 99.44, ΔAIC = 7.89)
- Better model fit associated with lower IMS (t(177) = 3.38, p < .001) and higher explicit prejudice (t(177) = −2.16, p = .032)
- Pro-White initial expectancy in first 50 trials (OR = 3.08, 95% CI [1.30, 7.31])

**Effect sizes:**

- Main Results:
- White players chosen more than Black players (OR = 4.33, 95% CI [1.17, 16.06])
- Reward rate effect on choice (OR = 38.41, 95% CI [22.02, 66.99])
- Race x IMS interaction marginally significant (OR = 0.85, 95% CI [0.72, 1.01], p = .058)
- Low-IMS: pro-White choice bias (β = .53, p = .015); high-IMS: no race effect (β = −.05, n.s.)
- Race x Explicit Prejudice interaction significant (OR = 1.03, 95% CI [1.01, 1.05])
- High-prejudice participants: pro-White bias (β = .88); low-prejudice: no race effect (β = −.27, n.s.)
- Explicit prejudice fully mediated IMS effect on choice bias (indirect effect: β = −.012, 95% CI [−0.03, 0.00], p = .044)
- IAT did not moderate race effect on choice (Race x IAT: OR = 1.60, n.s.)
- No race effect on perceived reward rates (β = 1.83, n.s.)
- Self-reported liking higher for Black than White players on average (β = −10.67, 95% CI [−20.03, −1.30])
- Best-fitting model: group-based prior + learning (AIC = 94.33 vs. group-based prior AIC = 98.62, ΔAIC = 6.60; group-based learning AIC = 99.44, ΔAIC = 7.89)
- Better model fit associated with lower IMS (t(177) = 3.38, p < .001) and higher explicit prejudice (t(177) = −2.16, p = .032)
- Pro-White initial expectancy in first 50 trials (OR = 3.08, 95% CI [1.30, 7.31])

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (Black and White interaction partners) [social] |
| Source content | outcome (monetary sharing feedback: shared or not) [non-social] |
| Target type | other (Black and White interaction partners) [social] |
| Target content | state (mental state; reward value / cooperativeness) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with group-based prior (P) and separate learning rates by race (α_white, α_black; 1 β) — "Prior + Learning model

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- P: group-based prior (initial Q-value offset for White [+P] vs. Black [-P] players) [S]
- α_white: learning rate for White players [S]
- α_black: learning rate for Black players [S]
- β: inverse temperature (softmax)  Note: In Study 2, learning rate estimates were higher for White than Black players (reported in supplement only). Mean fitted values not reported in main text.

**Update rule (LLM generated):**

```text
Study 1 Methods, Eqs. 1-2 (p. 7-8): Q^{t=0}_{white} = P, and Q^{t=0}_{black} = −P (1); Q^{t+1}_{i, race} = Q^{t}_{i, race} + α_race (R^t − Q^{t}_{i, race}) (2), 'where Q_{i, race} is the action value of selecting player i with a specific race in trial t, R is the reward received in trial t, and α_race denotes the learning rate parameter ... which differs by target race'
```

**Social term (LLM generated):**

```text
Eq. 1 (p. 7): Q^{t=0}_{white} = P, Q^{t=0}_{black} = −P, 'where P denotes a prior for either White or Black players, such that participants show a race-based preference before interactions occur'; Eq. 2: α_race (separate α_white, α_black) 'such that prediction errors experienced when choosing Black players may be processed differently than prediction errors experienced when choosing White players'
```

**Social parameter(s):** P (group-based prior): captures race-biased initial expectancy; α_white and α_black (separate group-based learning rates): capture race-dependent updating of reward representations

**Social parameter, fitted value:** P

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Unbiased model | Rescorla-Wagner | 2 | AIC |
| Group-based prior model | Rescorla-Wagner | 3 | AIC |
| Group-based learning model | Rescorla-Wagner | 3 | AIC |
| Group-based prior + learning model (winning) | Rescorla-Wagner | 4 | AIC |
| Group-based prior + valence learning model | Rescorla-Wagner | 6 | AIC |
| Ingroup reward model | Rescorla-Wagner | unknown | AIC |

**Comparison metric:** AIC

**Fitting method:** individual-level-fit

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** experiment (race of interaction partner (Black vs White players) in a money-sharing reward-learning game, within-subject)

**Field of study:** Neuroscience

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 179 (after exclusions from 197 recruited; 61 female, 74 male, 40 unreported gender; M_age = 43.32, SD = 11.27); White American CloudResearch participants

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://aspredicted.org/31S_ZH6)

**Role of modeling:** characterization (The best-fitting 'group-based prior + learning' model captured the race effect via a pro-White initial expectancy (prior) and separate learning rates for Black vs White players, an effect stronger among low internal-motivation participants.)

**Code / repository:** [https://osf.io/rnjgh](https://osf.io/rnjgh)

**Limitations (from the paper):**

- Could not reliably determine whether learning rates for White and Black players differed in magnitude
- participant-level parameter estimates may be highly variable and unstable
- reduced social interactions to most essential elements at expense of ecological validity
- limited to American context with White participants
- IMS administered toward end of expanded questionnaire set may have influenced effect size
- the specific processes through which internal motivation and prejudice modulated learning remain unclear

**Future directions (from the paper):**

- In future research, other computational procedures may be used to obtain valid participant-level parameter estimates to address potential differences [in whether learning rates differ in magnitude by race].
- Having demonstrated a basic effect of race on social instrumental learning in a relatively minimal interaction context, subsequent work may build on these findings to understand how this effect will generalize to more complex forms of interaction.
- An important goal of future research is to determine specifically how these, and other aspects of internal motivation and prejudice can modulate intergroup instrumental learning.
- It is also crucial to study processes from the perspective of minority group members, and additional research will need to explore potential variations in these processes in other contexts and from other perspectives.
- In future research, integration of instrumental learning with existing impression formation approaches may yield a more comprehensive account of race effects on social interaction.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params (mean fitted values): LOW — not reported in main text; supplement reference only
- model_params (learning rate difference): MEDIUM — authors note in Study 2 learning rates higher for White than Black players but caution against interpretation
- all_models_tested (n_params for some models): LOW — full specifications in supplement only
- wc_guidelines Rule 5: MEDIUM — may be in supplement
- wc_guidelines Rule 6: MEDIUM — may be in supplement

---

Study ID `a91b86671d398f473_s2` · [Open this study on the review website](../index.html#paper/traast2024b)
