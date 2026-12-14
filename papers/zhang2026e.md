# Zhang et al. (2026), Study 3 of 3

**Egocentric belief attribution enables higher level Theory of Mind computation in group interactions**

Zhang, S., Wang, H., & Báez-Mendoza, R. (2026). Egocentric belief attribution enables higher level Theory of Mind computation in group interactions. bioRxiv. https://doi.org/10.64898/2026.03.27.714726

2026 · preprint (bioRxiv, version 3) · [DOI: 10.64898/2026.03.27.714726](https://doi.org/10.64898/2026.03.27.714726)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](zhang2026c.md) · [Study 2](zhang2026d.md) · Study 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether participants actually maintain a mental representation of their co-players in social exchange, tested by asking Receivers to guess whom the Actor will choose while the Actor decides.

**Study focus (LLM generated):** Reciprocity and alternation in repeated group resource exchange with explicit prediction of others' choices; test of whether participants hold a mental model of co-players (egocentric belief attribution)

**Task description:** Three same-gender participants seated at separate PCs in one testing room played a 90-trial Giving Game with guesses: while the Actor decided which of the two Receivers to give the endowed token to, each Receiver simultaneously guessed whom the Actor would choose; only the Actor's decision was then revealed. Guesses were unpaid; tokens were converted to money (1 token = 0.5 CNY) on top of a 15 CNY show-up fee.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the two co-players' observed token-giving choices each trial (who gave to whom, i.e., whether the participant was reciprocated), plus self; one's own previous allocations |
| Target (learns about) | other; each co-player's tendency (probability) to give to the participant versus to the third player, and (Mental Infer) the co-players' estimates of others' tendencies, assumed equal to one's own |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | η (learning rate), λ (alternating vs reciprocity weight), β (inverse temperature), and a mental-update learning rate η' that the authors constrain to reduce the parameter count; likely 3 free parameters, possibly 4 |
| Y, fit to | choice behavior (Actor's binary sending choices and Receivers' binary guesses of the Actor's choice, fitted jointly by all models) |

## Computational level

**Players:** Multi-agent (triad of three real human participants), symmetric roles rotating pseudo-randomly (each player is Actor once per three-trial round; two Receivers per trial); each participant learns about two co-players.

**Agent constellation:** Group

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Affective, moral and prosocial learning; Reciprocity; Partner choice; Strategic and recursive reasoning; Belief and knowledge inference; Self-other distinction

**Agent goal:**

- Prediction: Explicitly predicting, as a Receiver, which of the two other players the Actor will give the token to on the current trial, and tracking each co-player's probability of giving to oneself
- Inference: Inferring co-players' giving tendencies and their beliefs about others' tendencies by attributing one's own estimates to them (Mental Infer model, egocentric second-order belief approximation)
- Evaluation: Evaluating each potential Receiver's value as a lambda-weighted combination of an alternating term and a reciprocity term when acting
- Action / policy: Choosing which of the two Receivers to give the token to on each Actor trial (Luce rule), and choosing a guess on each Receiver trial
- Simulation / planning: Simulating the Actor's choice by running an Alternating Reciprocity model of the Actor with one's own estimates and one's own lambda weight, to generate the guess of whom the Actor will choose

**Partner type:** human (Two real co-participants of the same gender seated at separate PCs in one testing room, no talking allowed; only the Actor's decision was revealed, guesses were not)

**Setting:** lab

**Stimuli:** Lab game interface on PCs, tokens, other players' giving choices revealed each trial, simultaneous guess prompt for Receivers; monetary bonus.

### Main results and effect sizes

- Sending behavior replicated: above-chance switching (60.34%; beta(SE) = 0.93(0.19)), reciprocity effect (58.13% vs 62.37%; beta(SE) = 0.21(0.10)), no temporal trend (beta(SE) = 0.00(0.11)).
- Receivers guessed the Actor's choice above chance (54.76%; beta(SE) = 0.41(0.09)) and improved over rounds (beta(SE) = 0.15(0.07)); guess accuracy did not differ by reciprocation (beta(SE) = -0.12(0.07)).
- Receivers guessed that the Actor would switch more often than chance (53.47%; beta(SE) = 0.29(0.13)); this was reproduced only by the Mental Infer model (simulated 54.80%; the three naive models predicted below-chance guessing of a switch, 45.15% to 47.48%).
- Participants' own switch probability correlated with their guessed switch probability for others (R = 0.56); reproduced by the Mental Infer (R = 0.60) and Reciprocity (R = 0.49) models but not by Alternating (R = -0.11) or Alternating Reciprocity (R = 0.15).
- The Mental Infer model, fitted jointly to sending and guessing choices, had the lowest AIC (Figure 4b); above-chance guess accuracy was reproduced only by the Mental Infer (53.97%) and Reciprocity (51.73%) models.

**Effect sizes:**

- Mixed-model coefficients beta(SE): switch vs chance 0.93(0.19); reciprocated vs not 0.21(0.10); guess accuracy vs chance 0.41(0.09); guess-accuracy trend over rounds 0.15(0.07); guess-a-switch vs chance 0.29(0.13). Pearson R = 0.56 between own switch probability and guessed switch probability of others (simulated: Mental Infer R = 0.60, Reciprocity R = 0.49, Alternating R = -0.11, Alternating Reciprocity R = 0.15). No d, eta-squared or BF; AIC differences shown only graphically.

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

**Fitted data:** choice behavior (Actor's binary sending choices and Receivers' binary guesses of the Actor's choice, fitted jointly by all models)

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

**Method:** behavioural (laboratory; live three-player groups in one room)

**Population:** healthy adults (university students) (mean 19.98 (SD 1.86); range not reported)

**Sample size:** N = 96 participants in 32 same-gender triads (72 female); mean age 19.98 (SD 1.86); Beijing Forestry University students tested in the lab; no groups dropped out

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

Study ID `ada69fb74f523c44c_s3` · [Open this study on the review website](../index.html#paper/zhang2026e)
