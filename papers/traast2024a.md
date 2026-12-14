# Traast et al. (2024), Study 1 of 2

**Race effects on impression formation in social interaction: An instrumental learning account**

Traast, I. J., Schultner, D. T., Doosje, B., & Amodio, D. M. (2024). Race effects on impression formation in social interaction: An instrumental learning account. *Journal of Experimental Psychology: General*, *153*(12), 2985–3001. https://doi.org/10.1037/xge0001523

2024 · peer-reviewed journal · [DOI: 10.1037/xge0001523](https://doi.org/10.1037/xge0001523) · [code/repository](https://osf.io/rnjgh)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](traast2024b.md)

Tags: preregistered, code available, online, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** White participants favored White over Black partners who behaved identically, and the bias operated through the expectations brought to the interaction rather than through any difference in how feedback was absorbed or in what participants reported perceiving. Participants motivated to respond without prejudice did not show the effect, so the bias is neither automatic nor uniform.

**Research question (LLM generated):** Whether the race of an interaction partner biases how people learn that partner's cooperativeness when actual behavior is equated.

**Study focus (LLM generated):** Intergroup impression formation via instrumental learning; how race biases social reward learning through expectancies (priors) and updating (learning rates)

**Task description:** White American participants played a probabilistic money-sharing game with 8 fictitious players (4 Black, 4 White) presented in fixed Black-White pairs with varying reward rates (70/30, 60/40, 40/60, 30/70). In a training phase, participants chose between paired players and received binary sharing feedback; in a test phase, they chose between all possible Black-White pairings without feedback to assess learned reward preferences.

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

**Agent constellation:** Group (8 distinct fictitious players (4 Black, 4 White) are learned about across trials in fixed pairwise presentations; multiple non-network social targets encountered across the task rather than a single dyadic partner.)

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Prejudice and intergroup bias; Intergroup impression formation; Trait and impression learning

**Agent goal:**

- Prediction: Predicting whether the chosen Black or White player will share 1 point or 0 points on the coming trial.
- Evaluation: Maintaining and updating a reward value Q for each individual player, anchored on a race-based prior P and updated at race-specific learning rates.
- Action / policy: Choosing which member of each Black-White player pair to interact with, in training and in the no-feedback test phase over all possible cross-race pairings.

**Partner type:** artificial (The eight 'players' were fictitious, described as past participants but responding with experimenter-fixed probabilistic reward rates (70/30, 60/40, 40/60, 30/70); faces from the Chicago Face Database.)

**Setting:** online

**Stimuli:** Face photographs from Chicago Face Database (smiling), binary monetary feedback (shared: +1 / shared: 0)

**Keywords:** prejudice, reinforcement, learning, social, computational

### Main results and effect sizes

- Main Results:
- Participants learned to choose higher-rewarding players (OR = 9.08, 95% CI [5.89, 13.99])
- White players chosen more than Black players despite equivalent reward rates (OR = 6.43, 95% CI [2.55, 16.19])
- Race effect moderated by IMS (Race x IMS interaction: OR = 0.79, 95% CI [0.70, 0.89])
- Low-IMS participants showed race effect on choice (β = .57), high-IMS did not (β = −.28, n.s.)
- Initial pro-White preference in first 50 training trials (OR = 2.78, 95% CI [1.44, 5.34])
- Race effect on choice independent of perceived reward rates (OR = 4.01, 95% CI [1.92, 8.38] after covariate adjustment)
- No race effect on self-reported perceived reward rates (β = 1.83, n.s.)
- Best-fitting computational model: group-based prior + learning (AIC = 101.17 vs. group-based prior AIC = 102.32, group-based learning AIC = 103.49, unbiased model worst)

**Effect sizes:**

- Main Results:
- Participants learned to choose higher-rewarding players (OR = 9.08, 95% CI [5.89, 13.99])
- White players chosen more than Black players despite equivalent reward rates (OR = 6.43, 95% CI [2.55, 16.19])
- Race effect moderated by IMS (Race x IMS interaction: OR = 0.79, 95% CI [0.70, 0.89])
- Low-IMS participants showed race effect on choice (β = .57), high-IMS did not (β = −.28, n.s.)
- Initial pro-White preference in first 50 training trials (OR = 2.78, 95% CI [1.44, 5.34])
- Race effect on choice independent of perceived reward rates (OR = 4.01, 95% CI [1.92, 8.38] after covariate adjustment)
- No race effect on self-reported perceived reward rates (β = 1.83, n.s.)
- Best-fitting computational model: group-based prior + learning (AIC = 101.17 vs. group-based prior AIC = 102.32, group-based learning AIC = 103.49, unbiased model worst)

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
- β: inverse temperature (softmax)  Note: Mean fitted parameter values not reported in main text; authors explicitly caution against interpreting participant-level estimates due to instability; estimates referenced as available in online supplemental materials only.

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

**Sample size:** N = 239 (after exclusions from 305 recruited; 112 female, 116 male, 11 unreported gender; M_age = 39.91, SD = 11.60); White American MTurk participants

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (https://aspredicted.org/LGA_BHZ)

**Role of modeling:** characterization (The best-fitting 'group-based prior + learning' model captured the race effect via a pro-White initial expectancy (prior) and separate learning rates for Black vs White players, an effect stronger among low internal-motivation participants.)

**Code / repository:** [https://osf.io/rnjgh](https://osf.io/rnjgh)

**Limitations (from the paper):**

- Could not reliably determine whether learning rates for White and Black players differed in magnitude
- participant-level parameter estimates may be highly variable and unstable
- reduced social interactions to their most essential elements (action and feedback), prioritizing experimental control at the expense of ecological validity
- findings limited to the American context with White participants' perceptions of Black and White people
- deviated from preregistered sample size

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

- model_params (mean fitted values): LOW — authors explicitly declined to interpret participant-level parameter estimates; values referenced only in supplement
- all_models_tested (n_params for ingroup reward model): LOW — not specified in main text; described only as available in supplement
- wc_guidelines Rule 5 (parameter recovery): MEDIUM — may be in supplement but supplement not accessible
- wc_guidelines Rule 6 (model recovery): MEDIUM — may be in supplement but supplement not accessible

---

Study ID `a91b86671d398f473_s1` · [Open this study on the review website](../index.html#paper/traast2024a)
