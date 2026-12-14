# Park et al. (2019)

**Neural computations underlying strategic social decision-making in groups**

Park, S. A., Sestito, M., Boorman, E. D., & Dreher, J.-C. (2019). Neural computations underlying strategic social decision-making in groups. Nature Communications, 10, 5287. https://doi.org/10.1038/s41467-019-12937-5

2019 · peer-reviewed journal · [DOI: 10.1038/s41467-019-12937-5](https://doi.org/10.1038/s41467-019-12937-5)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 10

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How does the brain compute individual utility and long-term group utility, and update beliefs about the decisions of other group members, to make strategic contribution decisions in repeated threshold public goods games under the volunteer's dilemma.

**Study focus (LLM generated):** Cooperation learning and strategic decision-making in groups. Participants repeatedly played a threshold public goods game (PGG) under a volunteer's dilemma with the same four other 'members', and had to track and update a belief about how likely another group member is to free-ride, then trade that belief off against two competing utilities: the immediate individual utility of free-riding versus contributing on the current round, and the cumulative long-term group utility available over the remaining rounds. The paper asks how the brain computes each utility, how the belief about others is updated, and how the two utilities inform switching between strategies.

**Task description:** Participants in the scanner played 12 blocks of a 15-round threshold public goods game, believing they were grouped with four other human players (in fact a computer algorithm), and on each round chose privately whether to contribute their 1 monetary unit endowment or free-ride, receiving feedback on the number of contributors and on whether the group reward (2 MU each) was generated. Public goods were produced only if at least k members contributed (k=2, stronger volunteer's dilemma, or k=4, weaker), so the value of contributing depended on beliefs about how many others would contribute.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | group; the aggregate number of other members who contributed versus free-rode on the previous round, plus one's own monetary outcome (whose prediction error scales the learning rate) |
| Target (learns about) | group/other; the probability that another member will free-ride (gamma), and thereby the long-term group utility of continuing to cooperate with this group |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | ω, π, λ, α, θ |
| Y, fit to | choice behavior (binary contribute versus free-ride decisions across 12 games x 15 rounds). Reaction times were tested against a model-derived difficulty term but were not fitted. Model latent variables (I, G, gamma, wPE, delta-Q) were then used as parametric fMRI regressors; the model was not fit to neural activity. |

## Computational level

**Players:** Single agent (participant), multi-agent group (group of N=5: participant plus 4 other 'members'); partners anonymous and interchangeable, feedback given only as the aggregate number of contributors; group membership re-shuffled at the start of each of the 12 games, so the same partners persisted only within a 15-round block

**Agent constellation:** Group

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Cooperation, collaboration and coordination; Belief and knowledge inference; Strategic and recursive reasoning

**Agent goal:**

- Prediction: Predicting the likelihood that other group members will free-ride on the upcoming round (gamma), updated from the revealed proportion of free-riders via a social prediction error whose learning rate is modulated by the reward prediction error.
- Inference: Inferring the other members' intention to free-ride or contribute from the aggregate feedback on the number of contributors, including tests of second- and third-order beliefs about others' beliefs.
- Evaluation: Evaluating the immediate individual utility of contributing versus free-riding (I_t, encoded in vmPFC) and integrating it with group utility into a decision value Q_t = omega*I_t + (1-omega)*G_t.
- Action / policy: Choosing on each round whether to contribute the 1 MU endowment or free-ride, and switching strategy when the alternative has higher expected utility (vlPFC and ACC).
- Simulation / planning: Computing the long-term group utility G_t, the cumulative expected public-goods reward over the remaining rounds (T-t+1) of the same group, encoded in lateral frontopolar cortex.

**Partner type:** artificial (Participants were told they played with 19 other participants in another room, randomly arranged into groups of five; in fact the other four members' decisions were generated by a computer algorithm calibrated on real human PGG data, and only participants who believed they had interacted with real humans (post-scan social contextualization score) were analyzed.)

**Setting:** lab

**Stimuli:** Schematic person icons (yellow icon = participant's own choice, white icons = others' choices) positioned left/right for keep versus contribute; an orange rectangle marking the decision threshold k; monetary units; on-screen display of the current round t and the number of remaining interactions (T-t+1)

### Main results and effect sizes

- Participants contributed more under the weaker volunteer's dilemma (k=4) than the stronger one (k=2) (t24 = 5.01, paired t test); the difference held across trials after FDR correction
- Contribution rate decayed over rounds within a game, and decayed more steeply under the stronger volunteer's dilemma (t24 = 2.16, paired t test)
- A model-free logistic regression on trial history showed participants did not simply repeat what had worked: contribution was not predicted by the previous number of free-riders (t24 = 1.73) nor by previous success in generating the public goods (t24 = -0.30)
- The social learning model (weighted sum of immediate individual utility I_t and long-term group utility G_t, with belief gamma_t about others' free-riding updated by a social prediction error) fit best by BIC (SL -6149; myopic -5721; group utility -5713; inequity aversion -4220) and won Bayesian model selection on protected exceedance probability (value shown only in Fig. 2b, not reported numerically)
- Higher-order (2nd, 3rd order) belief versions of the social learning model did not fit better than the 1st-order belief model (Supplementary Fig. 4, -2 log likelihood; no numeric values reported)
- Leave-one-block-out cross-validated simulation reproduced the k=4 > k=2 contribution difference and the model-free regression pattern, and predicted switch/stay decisions correctly on 131.9 +/- 5.1 of 168 trials, above a number-matched shuffled baseline (t24 = 4.99); switch decisions specifically were predicted above baseline (t24 = 2.56)
- vmPFC (T = 5.82) and right anterior insula (T = 6.67) activity at the outcome of round t-1 correlated negatively with individual utility I_t, i.e. tracked the expected immediate reward of free-riding relative to contributing
- Right lateral frontopolar cortex (T = 6.17), bilateral inferior parietal lobule (T = 6.06 left, 4.35 right) and precuneus (T = 5.51) correlated positively with group utility G_t, the cumulative pending rewards over remaining interactions
- ACC gyrus tracked gamma_t, the belief that another member would free-ride (T = 4.61); bilateral TPJ tracked (1 - gamma_t), the belief that another member would contribute (T = 5.42 left, 5.81 right)
- Switching strategy at round t was predicted by activity at the previous outcome in right vlPFC (T = 4.35) and ACC (T = 5.23)
- PPI with ACC and vlPFC seeds, modulated by the model-predicted change in decision value (delta-Q = Q_t - Q_t-1), showed increased coupling with right lFPC (T = 4.58) and decreased coupling with vmPFC (T = 4.66) as the probability of switching to contribution rose
- Model-estimated decision difficulty (|p(C) - 0.5| - 1) did not explain reaction times (t24 = -0.16)

**Effect sizes:**

- No standardized effect sizes (no d, r, eta-squared, R-squared, BF or odds ratio) are reported anywhere in the main text or supplement. The paper reports only test statistics: paired/one-sample t values with df = 24 for behavior (t24 = 5.01 for k=4 > k=2 contribution; t24 = 2.16 for steeper decay under k=2; t24 = 1.73 and -0.30 for the null model-free regressors; t24 = 4.99 and 2.56 for model-based simulation versus shuffled baseline; t24 = -0.16 for RT), peak-voxel T values for fMRI clusters (range 4.35-6.67, listed per region in coordinates_peak), and BIC sums for model comparison (SL -6149; myopic -5721; group utility -5713; inequity aversion -4220). The BMS protected exceedance probability favoring the social learning model is shown graphically in Fig. 2b but no numeric value is given.

### Source and target

| Role | Coded value |
|---|---|
| Source type | **joint** - (social): group (the four other members of the five-person group, whose decisions are revealed only in aggregate as the number of contributors/free-riders) AND (non-social): self (one's own monetary payoff on the previous round) |
| Source content | **joint** - (social): action/policy (the proportion of other members who contributed versus free-rode at round t-1, which drives the social prediction error PE_S) AND (non-social): outcome (the participant's own monetary outcome at round t-1, whose reward prediction error PE_R multiplicatively boosts the learning rate on the social prediction error) |
| Target type | group (the other four members, treated interchangeably; feedback was anonymous so participants could not track individuals) [social] |
| Target content | action/policy (gamma_t, the belief about the probability that one of the other members will free-ride on the current round; the authors also describe this as a belief about the 'intention' of others, i.e. a mental-state reading of a decision policy). This belief in turn feeds two derived non-social/social value quantities: individual utility I_t and group utility G_t (expected outcomes for self and for the group). [social] |

## Algorithmic level

**Winning model:** Social learning model: p(C_t) = logit(Q_t), Q_t = omega*I_t + (1-omega)*G_t, with belief update gamma_t = gamma_t-1 + f((alpha + theta*PE_R)*PE_S); 5 parameters (omega, pi, lambda, alpha, theta)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Mixed-strategy expected-utility model from evolutionary game theory (Archetti volunteer's dilemma equilibrium for I_t; Wunder et al. cumulative discounted group return for G_t), combined with a delta-rule (Rescorla-Wagner form) update of the belief gamma about others' free-riding whose learning rate is dynamically scaled by the absolute reward prediction error (Pearce-Hall-like), and a logistic (softmax) choice rule

**Class:** Belief updating about others' decisions via prediction error learning, feeding utility maximization over an immediate self-directed utility and a prospective group-directed utility

**MB / MF / Bayesian:** MB (model-based). The winning model carries an explicit forward model of how the group will behave and of the rewards pending over the remaining interactions (G_t discounts over T-t+1), and the authors state that 'repeated social interactions can be accounted by model-based reinforcement learning'. The belief update itself uses a model-free delta rule, so the algorithm is strictly a model-based utility computation driven by a delta-rule-updated belief.

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- omega [S, partly]: weight assigned to individual utility I_t (1 - omega is the weight on group utility G_t), mean 0.65 +/- 0.07 SEM; pi [S]: tendency to make an altruistic, other-regarding contribution (pi > 0 altruistic, pi = 0 indifferent to others' payoffs, pi < 0 selfish), mean 0.16 +/- 0.16 SEM; lambda: subjective cost of contribution (lambda < 0), mean -2.10 +/- 0.45 SEM; alpha [S]: learning rate on the social prediction error updating the belief gamma about others' free-riding, mean 0.51 +/- 0.06 SEM; theta [S]: weighting term by which the absolute reward prediction error boosts the learning rate on the social prediction error, mean 0.13 +/- 0.02 SEM. All values are group means +/- SEM from Table 1. Group utility model parameters: chi = 9.30 +/- 4.55, zeta = -30.91 +/- 4.92, alpha = 0.56 +/- 0.06, theta = 0.12 +/- 0.02. Myopic model: omega = 11.04 +/- 2.76, pi = 0.34 +/- 0.19, lambda = -2.98 +/- 1.09, alpha = 0.59 +/- 0.06, theta = 0.14 +/- 0.04. Inequity aversion model: delta = 16.39 +/- 7.11, epsilon = 0.61 +/- 0.42, kappa = 1.37 +/- 1.00.

**Update rule (LLM generated):**

```text
γ_t = γ_{t−1} + f(α + θ PE_R) PE_S, where PE_S = (F_{t−1}/N − 1) − γ_{t−1} and PE_R = |R Σ_{i=0}^{N−k} Γ^i_{t−1} − R_{t−1}| (Eq. 10, Methods 'The beliefs about the decisions of others', p. 9); choice: p(C_t) = logit(Q_t), Q_t = ωI_t + (1 − ω)G_t (Eq. 1, p. 3)
```

**Social term (LLM generated):**

```text
PE_S = (F_{t−1}/N − 1) − γ_{t−1} (social prediction error: revealed proportion of free-riders among the others minus the belief γ) in Eq. 10; I_t = λ + Γ^{N−k}_t R + π Γ^{N−k}_t R (N − 1) (Eq. 7, other-regarding term π); Γ^{N−k}_t = C(N−1, N−k) γ_t^{N−k} (1 − γ_t)^{k−1} (Eq. 9) (Methods, p. 9)
```

**Social parameter(s):** alpha - learning rate governing how much the social prediction error (difference between the predicted and the revealed proportion of other members free-riding) updates the belief gamma about others' decisions (mean 0.51). theta - the degree to which one's own absolute reward prediction error inflates that social learning rate (mean 0.13), i.e. belief updating about others accelerates after a violated expectation about the group reward. pi - other-regarding weight capturing how much the payoffs given to other group members enter one's own utility (mean 0.16). (1 - omega) - the weight placed on group utility relative to individual utility (mean 0.35).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Social learning model (winning) | mixed-strategy expected utility + delta-rule belief updating with reward-PE-modulated learning rate | 5 | BIC = -6149; won Bayesian model selection (protected exceedance probability, value not reported numerically) |
| Myopic model (individual utility only) | mixed-strategy expected utility + delta-rule belief updating | 5 | BIC = -5721 |
| Group utility model (also called the forward-looking model in the main text; long-term collective utility only) | discounted cumulative group return + delta-rule belief updating | 4 | BIC = -5713 |
| Inequity aversion model | inequity-aversion utility with decaying contribution probability | 3 | BIC = -4220 |
| Model-free analysis (MF; logistic regression on trial history t-1 to t-3) | descriptive logistic regression | not reported | included as a comparator in the Bayesian model selection in Fig. 2b; no BIC reported in Table 1 |
| 2nd-order belief version of the social learning model | iterated (level-k) belief model | 5 | -2 log likelihood, worse than 1st-order (Supplementary Fig. 4; no numeric values reported) |
| 3rd-order belief version of the social learning model | iterated (level-k) belief model | 5 | -2 log likelihood, worse than 1st-order (Supplementary Fig. 4; no numeric values reported) |

**Comparison metric:** Bayesian information criterion (summed over trials across participants) plus random-effects Bayesian model selection (protected exceedance probability, Stephan et al. 2009); leave-one-block-out (12-fold) cross-validated predictive likelihood; change in -2 log likelihood when individual free parameters were fixed, and when the level of iterative reasoning was varied

**Fitting method:** individual-level-fit (maximum likelihood estimation of alpha, theta, omega, pi, lambda per participant against each participant's binary contribution choices, likelihood in Eq. 12), followed by group-level random-effects Bayesian model selection across participants; additionally cross-validated with leave-one-block-out simulate-and-compare

**Fitted data:** choice behavior (binary contribute versus free-ride decisions across 12 games x 15 rounds). Reaction times were tested against a model-derived difficulty term but were not fitted. Model latent variables (I, G, gamma, wPE, delta-Q) were then used as parametric fMRI regressors; the model was not fit to neural activity.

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

**fMRI model type:** model-based fMRI (parametric regressors) for GLM1 (individual utility I and group utility G) and GLM2 (belief gamma); univariate GLM for GLM3 (Switch > Stay categorical contrast); psychophysiological interaction (PPI) analysis with ACC and right vlPFC seeds

**Analysis type:** both (GLM1-GLM3 whole-brain, FWE cluster-level corrected at p < 0.05 from an initial uncorrected threshold of p < 0.001; PPI effects tested with small-volume correction within anatomically defined ROIs, the 11m and FPl parcels of Neubert et al., and PPI seed ROIs defined as 8 mm spheres at the GLM3 vlPFC and ACC peaks)

**Contrasts:**

- I_t (individual utility) at outcome of trial t-1, negative correlation: vmPFC, right anterior insula (GLM1
- whole-brain FWE cluster-corrected)
- G_t (group utility) at outcome of trial t-1, positive correlation: right lFPC, bilateral inferior parietal lobule, precuneus (GLM1)
- gamma_t (belief that another member free-rides) at outcome: ACC gyrus (GLM2)
- (1 - gamma_t) (belief that another member contributes) at outcome: bilateral TPJ (GLM2)
- Switch > Stay at the outcome of trial t-1: right vlPFC, ACC (GLM3)
- PPI, seeds ACC + right vlPFC, psychological modulator delta-Q = Q_t - Q_t-1 (model-predicted change in decision value toward contribution): positive coupling with right lFPC, negative coupling with vmPFC (small-volume corrected within anatomically defined prefrontal parcels 11m and FPl)
- Control analysis at the decision phase rather than the outcome phase: vmPFC (0, 59, 1) negatively with I_t and lFPC (39, 44, 1) positively with G_t, but not significant after whole-brain FWE cluster correction (Supplementary Fig. 6)

**Key regions:** Immediate individual utility (relative value of free-riding) in vmPFC and right anterior insula; long-term group utility in right lateral frontopolar cortex, bilateral inferior parietal lobule and precuneus; belief that others will free-ride in ACC gyrus, and the complementary belief that others will contribute in bilateral TPJ; strategy switching in right vlPFC and ACC, which change their coupling with lFPC (positively) and vmPFC (negatively) as the model-predicted decision value shifts toward contributing.

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, insula, TPJ, PCC/precuneus, ACC, dlPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Ventromedial prefrontal cortex (vmPFC), individual utility I_t | 0 | 56 | -2 |
| Insula (right), individual utility I_t | 36 | -1 | 7 |
| Lateral frontopolar cortex (right), group utility G_t | 24 | 50 | -8 |
| Inferior parietal lobule (left), group utility G_t | -39 | -58 | 37 |
| Inferior parietal lobule (right), group utility G_t | 45 | -52 | 34 |
| Precuneus, group utility G_t | -6 | -67 | 43 |
| Anterior cingulate gyrus (ACCg), belief gamma_t (other free-rides) | 0 | 20 | 31 |
| Temporoparietal junction (left), belief 1 - gamma_t (other contributes) | -48 | -55 | 37 |
| Temporoparietal junction (right), belief 1 - gamma_t (other contributes) | 51 | -55 | 40 |
| Anterior cingulate cortex (ACC), Switch > Stay | 0 | 17 | 31 |
| Ventrolateral prefrontal cortex (right), Switch > Stay | 39 | 26 | 13 |
| Lateral frontopolar cortex (right), PPI positive connectivity | 30 | 50 | 1 |
| Ventromedial prefrontal cortex, PPI negative connectivity | 9 | 50 | -8 |
| vmPFC, individual utility I_t modeled at decision onset (not FWE-significant, uncorrected control analysis) | 0 | 59 | 1 |
| eral frontopolar cortex, group utility G_t modeled at decision onset (not FWE-significant, uncorrected control analysis) | 39 | 44 | 1 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T, model-based fMRI with parametric regressors plus PPI); behavioral

**Population:** Healthy adults (right-handed university students; no reported history of neurological or psychiatric disorder) (Mean 22.48 years +/- 0.33 SEM; no minimum or maximum age reported in the main text or supplement)

**Sample size:** N=30 right-handed university students recruited and scanned; N=25 analyzed (13 women; mean age 22.48 years +/- 0.33 SEM; no age range reported). The main text attributes the 5 exclusions to excessive head movement and low post-scan social contextualization score; the Supplementary Methods state that 4 participants were excluded for a social contextualization score more than 3 SD below the mean (normalized mean score for excluded participants 0.24 +/- 0.02; overall mean 0.82 +/- 0.16, n=30), implying 1 further exclusion for motion. No clinical or psychiatric group; all reported no history of neurological or psychiatric disorder.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The paper has no dedicated limitations section
- the following are the authors' own qualifications, quoted or closely paraphrased from the Discussion and Methods. 'It is important to note that here, we defined a change in strategic-decision as a change in model-predicted decision value, because it is not possible to dissociate a change in strategy from a change in behavioral response'
- 'The fact that participants, in this study, were less likely to use higher-order reasoning may be due to the feedback provided, to the finite number of interactions with the same partners and/or to the fact that we did not explicitly show the decision of each player but the proportion of contributors in the group'
- 'Note that other modeling approaches of these behavioral data are possible. In particular, a recent study used Partially Observable Model Decision Processes [to infer] the latent initial belief of each participant'
- the decisions of other group members were generated by a computer algorithm 'to control the underlying motivations of other individuals across participants', because 'if the behavior is uncontrolled but is acquired while facing real humans, then there is a very high chance that the participants could interact with individuals that have different motives underlying their decisions'
- 'these activations were not significant at the whole-brain FWE-corrected at the cluster level' for the decision-phase control analysis.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_family - MEDIUM. The authors never name a model family; 'social learning model' is their own label. The decomposition into an Archetti mixed-strategy expected-utility term (Eq. 7), a Wunder et al. discounted cumulative group return (Eq. 8) and a delta-rule belief update with a reward-PE-scaled learning rate (Eq. 10) is my reading of their equations, which are all given in full in the Methods.
- model_mb_mf - MEDIUM. The authors call the account 'model-based reinforcement learning' in the Discussion but never formally classify the model as MB, MF or hybrid; the belief update itself is a delta rule while the utility computation is prospective and model-based.
- model_params omega marked [S, partly] - MEDIUM. omega weights individual against group utility, so it is only indirectly a social parameter; theta [S] is a non-social (reward) prediction error scaling a social learning rate.
- effect_size - HIGH that no standardized effect sizes exist (I searched the full text and the full supplement); the listed t and T values are reported test statistics, not effect sizes.
- wc_rule3 - MEDIUM. Simulation is extensively described (synthetic agents, model-free analysis of synthetic data, switch-prediction accuracy) but it is performed with parameters already fitted to the participants' own other blocks, i.e. as validation rather than as a priori simulation before fitting. Scored Partial rather than Yes for that reason, and rather than No because substantial simulation work is shown.
- sample_size - MEDIUM on the exclusion breakdown. The main text says 5 excluded for movement and low contextualization; the supplement says 4 excluded for contextualization. The reconciliation (1 motion + 4 contextualization) is my inference, not stated.
- population_age_range - LOW. Only the mean and SEM (22.48 +/- 0.33) are given; no minimum or maximum age is reported anywhere.
- BMS protected exceedance probability - LOW/unverifiable. Reported only as a plotted bar in Fig. 2b.
- n_players for the model-free comparator model - cannot be determined; the number of free parameters in the model-free logistic regression entered into the BMS is not stated.
- Scanner identity - LOW. The paper names two different scanners in two places (see concerns).

---

Study ID `69641b3c5219ae8e0_s1` · [Open this study on the review website](../index.html#paper/park2019a)
