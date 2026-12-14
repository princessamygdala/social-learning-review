# Zhang et al. (2026), Study 2 of 3

**Egocentric belief attribution enables higher level Theory of Mind computation in group interactions**

Zhang, S., Wang, H., & Báez-Mendoza, R. (2026). Egocentric belief attribution enables higher level Theory of Mind computation in group interactions. bioRxiv. https://doi.org/10.64898/2026.03.27.714726

2026 · preprint (bioRxiv, version 3) · [DOI: 10.64898/2026.03.27.714726](https://doi.org/10.64898/2026.03.27.714726)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](zhang2026c.md) · Study 2 · [Study 3](zhang2026e.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the alternation between recipients observed in the Giving Game reflects a fairness concern, tested by adding random deductions to receivers' accounts so that earnings and reciprocity are decoupled.

**Study focus (LLM generated):** Reciprocity and alternation in repeated group resource exchange under random losses; test of whether alternation reflects fairness concern; egocentric belief attribution in tracking others' giving tendencies

**Task description:** Three participants, matched live online, played a 90-trial Giving Game with deduction: on each trial one player (the Actor) gave an endowed token to one of the two Receivers, after which one token was deducted from a randomly chosen Receiver's account and both the choice and the deduction were revealed to all players. Tokens were converted to money (1 token = GBP 0.03) on top of a GBP 2 base payment and a GBP 0.30 initial bonus to offset losses.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the two co-players' observed token-giving choices each trial (who gave to whom, i.e., whether the participant was reciprocated), plus self; one's own previous allocations |
| Target (learns about) | other; each co-player's tendency (probability) to give to the participant versus to the third player, and (Mental Infer) the co-players' estimates of others' tendencies, assumed equal to one's own |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | η (learning rate), λ (alternating vs reciprocity weight), β (inverse temperature), and a mental-update learning rate η' that the authors constrain to reduce the parameter count; likely 3 free parameters, possibly 4 |
| Y, fit to | choice behavior (Actor's binary sending choices) |

## Computational level

**Players:** Multi-agent (triad of three real human participants), symmetric roles rotating pseudo-randomly (each player is Actor once per three-trial round; two Receivers per trial); each participant learns about two co-players.

**Agent constellation:** Group

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Affective, moral and prosocial learning; Reciprocity; Partner choice; Fairness and inequity; Strategic and recursive reasoning; Belief and knowledge inference; Self-other distinction

**Agent goal:**

- Prediction: Predicting the probability that each co-player will give their token to the participant rather than to the third player (estimate updated by a delta rule from each observed giving choice)
- Inference: Inferring changes in each co-player's giving tendency after others' actions by attributing one's own estimates to them (Mental Infer model, egocentric second-order belief approximation)
- Evaluation: Evaluating each potential Receiver's value as a lambda-weighted combination of an alternating term and a reciprocity term; the study additionally tests whether Receivers' relative losses (fairness) enter this evaluation
- Action / policy: Choosing which of the two Receivers to give the token to on each Actor trial (Luce rule), with switch probability declining across rounds in this cohort
- Simulation / planning: Representing each co-player as an Alternating Reciprocity agent and running that model to adjust estimates of their future giving

**Partner type:** human (Two real co-participants matched live into a triad in a Prolific waiting room; the Actor's choice and the random deduction were revealed to all three players)

**Setting:** online

**Stimuli:** Online game interface (rotating table), tokens, other players' giving choices and a random one-token deduction from one Receiver revealed each trial; monetary bonus.

### Main results and effect sizes

- Above-chance switching replicated (mean switch probability 59.70%; beta(SE) = 0.95(0.24)); reciprocity effect replicated (57.87% reciprocated vs 62.34% not reciprocated; beta(SE) = 0.28(0.10)).
- Switch probability decreased across rounds (beta(SE) = -0.29(0.13)); the trend did not differ by reciprocation (beta(SE) = -0.10(0.09)).
- Contrary to a fairness account, the more tokens had been deducted from the previously rewarded Receiver relative to the other Receiver, the more likely the Actor was to switch away from them (beta(SE) = 0.15(0.04)); no model captured this effect because none included the deduction.
- The Mental Infer model again had the lowest AIC (Figure 3b); the Alternating Reciprocity model reproduced the same qualitative patterns (simulated switching 63.82% vs 60.93% for Mental Infer; reciprocity effect beta(SE) = 0.06(0.02) vs 0.07(0.03); temporal decline beta(SE) = -0.00(0.00) vs -0.03(0.00)).

**Effect sizes:**

- Mixed-model coefficients beta(SE) only: switch vs chance 0.95(0.24); reciprocated vs not 0.28(0.10); linear trend over rounds -0.29(0.13); relative deduction on switching 0.15(0.04). No d, r, eta-squared, R-squared or BF reported; AIC differences shown only graphically.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the two co-players in the triad; each co-player's choices are observed) and self (the participant's own previous allocations feed the alternating component) [social] |
| Source content | action (the Actor's binary choice of which Receiver gets the token; in Experiment 2 also the randomly assigned deduction, which no model used) [social] |
| Target type | other (each of the two co-players) [social] |
| Target content | action/policy (each co-player's estimated probability of giving to each other player, p_i) and, in the Mental Infer model, state (mental state: the co-players' estimates of others' giving tendencies, assumed equal to one's own) [social] |

## Algorithmic level

**Winning model:** Mental Infer model (eToM): delta-rule tracking of each player's giving probability p_i (learning rate eta) plus a mental-model update in which the participant assumes the other players act as Alternating Reciprocity agents and substitutes their own estimates for the others' (egocentric belief attribution), adjusting the estimate of P_i, ccw(i) by a first-order Taylor term (learning rate eta', constrained to reduce parameters); choice by Luce/softmax rule over a lambda-weighted sum of an alternating and a reciprocity component (inverse temperature beta). Exact equations were not recoverable from the text (see other_notes); fitted parameter values not reported.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / delta-rule reinforcement learning with softmax choice; the winning model adds a first-order Taylor-approximated mental-model update (simplified hierarchical ToM in the Hampton et al. 2008 tradition)

**Class:** prediction error learning of others' action tendencies combined with mentalizing (egocentric belief attribution: projecting one's own estimates onto co-players to simulate their decision rule)

**MB / MF / Bayesian:** MB/MF hybrid (model-free delta-rule tracking of giving probabilities plus a forward simulation of co-players' Alternating Reciprocity decision rule in the winning Mental Infer model; the three comparison models are MF)

**Learning algorithm class (LLM generated):** hybrid RL

**Parameters** ([S] marks a social parameter):

- eta: learning rate for the trial-by-trial delta-rule update of estimated giving probabilities p_i (all models); lambda [S]: weight of the alternating versus reciprocity component in the value of each co-player (Alternating Reciprocity and Mental Infer models; in Experiment 3 also attributed to others when generating guesses); beta: inverse temperature of the Luce/softmax choice rule; eta' [S]: learning rate of the mental-model (egocentric belief attribution) update of others' estimated tendencies in the Mental Infer model, constrained by the authors to reduce free parameters (constraint equation lost in text conversion). Mean fitted values are not reported anywhere in the text.

**Social parameter(s):** eta' (Mental Infer model): learning rate of the influence update in which the participant, assuming the other players follow an Alternating Reciprocity model and share the participant's own estimates (egocentric belief attribution), revises their estimate of each co-player's giving tendency after every observed action. Also lambda: weight balancing own-alternation versus others' reciprocation in valuing each co-player, projected onto others when guessing.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Reciprocity model | delta-rule (Rescorla-Wagner type) tracking of others' giving probabilities; softmax over reciprocity value only | not stated explicitly; from the prose eta (learning rate) and beta (inverse temperature), i.e., likely 2 | AIC |
| Alternating model | delta-rule tracking of own giving probabilities; softmax over alternating value only | not stated explicitly; likely eta and beta (2) | AIC |
| Alternating Reciprocity model | delta-rule tracking of all players' giving probabilities; softmax over lambda-weighted sum of alternating and reciprocity components | not stated explicitly; from the prose eta, lambda, beta (3) | AIC |
| Mental Infer model (eToM; winning) | delta-rule tracking plus mental-model (egocentric belief attribution) update of others' estimated tendencies via first-order Taylor approximation of the Alternating Reciprocity decision rule; softmax | not stated; eta, lambda, beta plus a mental-update learning rate eta' that the authors constrain ('we let ...' - the constraint equation is lost in text conversion); likely 3 or 4 | AIC |

**Comparison metric:** AIC (summed over participants; values shown graphically only)

**Fitting method:** individual-level-fit (maximum likelihood estimation per participant, nonlinear optimization with 100 random start points)

**Fitted data:** choice behavior (Actor's binary sending choices)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | No |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (online, Prolific; live three-player groups)

**Population:** healthy adults (online general population sample) (mean 37.72 (SD 11.30); range not reported)

**Sample size:** N = 90 participants in 30 triads (52 female); mean age 37.72 (SD 11.30); Europe-based Prolific sample, almost all from the UK; groups completing fewer than 20 trials removed (number not reported)

**Publication type:** preprint (bioRxiv, version 3)

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- No formal limitations section. The Discussion notes: 'the reciprocity observed in our experiments cannot be fully attributed to the participants' preference for reciprocity ... participants' reciprocating with others may also arise from a concern for reputation, rather than an intrinsic preference'
- the effect of the random deduction on switching 'was not captured by any of the computational models, as none explicitly accounted for such deduction'
- in Experiments 1 and 3 'all models except the Alternating model failed to capture this temporal stability'
- 'In Experiments 1 and 2, the Mental Infer model outperformed all the other models, yet the Alternating Reciprocity model still captured most of the participants' behavior'
- for parameter recovery, 'for the inverse temperature the correlation between simulated and recovered was relatively low but significant'.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model, model_params, all_models_tested (MEDIUM/LOW): equations dropped in text conversion; forms reconstructed from prose; n_params inferred, not stated. model_mb_mf (MEDIUM): delta-rule tracking of action tendencies (MF-type) with a forward mental simulation of others' decision rule in the winning model; classified as hybrid on that basis. effect_size (MEDIUM): beta(SE) from mixed models whose link function is not stated. wc_rule3 (MEDIUM): simulation described only after fitting (posterior predictive and recovery), not before. wc_rule9 (MEDIUM): no parameter or latent-variable analysis; scored No. sample_size (MEDIUM): text says data collection stopped at 30 groups but reports 31 triads for Experiment 1; number of excluded groups not reported. limitations_reported (MEDIUM): no formal limitations section; drawn from Discussion sentences.

---

Study ID `ada69fb74f523c44c_s2` · [Open this study on the review website](../index.html#paper/zhang2026d)
