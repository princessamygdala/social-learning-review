# Horita et al. (2017), Study 1 of 2

**Reinforcement learning accounts for moody conditional cooperation behavior: experimental results**

Horita, Y., Takezawa, M., Inukai, K., Kita, T., & Masuda, N. (2017). Reinforcement learning accounts for moody conditional cooperation behavior: Experimental results. Scientific Reports, 7, 39275. https://doi.org/10.1038/srep39275

2017 · peer-reviewed journal · [DOI: 10.1038/srep39275](https://doi.org/10.1038/srep39275)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](horita2017b.md)

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether moody conditional cooperation is observed in a repeated four-person prisoner's dilemma game and whether reinforcement learning models explain the observed cooperation as well as or better than CC/MCC behavioral rules.

**Study focus (LLM generated):** Cooperation learning in a repeated multiplayer prisoner's dilemma; whether moody conditional cooperation (cooperating when many peers cooperated last round, conditional on having cooperated oneself) arises, and whether payoff-based reinforcement learning describes the behavior at least as well as explicit conditional-cooperation and moody-conditional-cooperation rules.

**Task description:** Two hundred undergraduates played 20 rounds of a four-person repeated prisoner's dilemma implemented as a simultaneous pairwise gift-giving (donation) game, in which each round a participant either paid 3c to give c (worth b = 2c) to each of the three other group members or kept the endowment, with the same action required toward all three. Between subjects, group membership was either fixed for all 20 rounds or randomly reshuffled every round, and at the start of each round participants saw the previous-round decisions and earnings of everyone currently in their group.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other/group: the three co-players' cooperate/defect decisions in the previous round (CC and MCC models); self/world: the participant's own monetary earning in the previous round, which is jointly determined by all four members' actions (Bush-Mosteller and Roth-Erev models) |
| Target (learns about) | self: one's own propensity (probability or attraction score) to cooperate toward the group on the next round |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | φ (recency weight on the current payoff in attraction updating), λ (logit sensitivity to attraction scores); Roth-Erev model, fixed treatment. In the mixed treatment the lowest-AIC model was Bush-Mosteller with 3 parameters (β, A, p_1). |
| Y, fit to | choice behavior (trial-by-trial binary cooperate/defect decisions) |

## Computational level

**Players:** Multi-agent, symmetric: four-person groups of real human participants drawn each round from a 20-person subpopulation (participant plus 3 co-players); ten subpopulations of 20 in total

**Agent constellation:** Group

**Topic (LLM generated):** Social exchange; Reciprocity; Cooperation, collaboration and coordination

**Agent goal:**

- Evaluation: Evaluating one's own previous-round payoff against a fixed aspiration level (Bush-Mosteller satisfaction stimulus s = tanh[beta(r - A)]) or accumulating attraction scores for cooperate and defect (Roth-Erev) from realized earnings.
- Action / policy: Choosing whether to cooperate (donate to all three peers) or defect on each of 20 rounds, as a function of the peers' previous cooperation, one's own previous action and own previous payoff.

**Partner type:** human (Three real co-participants per round drawn from a 20-person subpopulation of Hokkaido University undergraduates, identified by random three-letter pseudonyms; same partners for 20 rounds (fixed treatment) or reshuffled every round (mixed treatment).)

**Setting:** lab

**Stimuli:** Text-based z-Tree decision screens on tablet computers showing each group member under a randomly generated three-letter pseudonym together with that member's previous-round decision and earnings; monetary outcomes in Japanese yen; no images, faces or communication

### Main results and effect sizes

- Cooperation declined over the 20 rounds in both the fixed and mixed treatments and was consistently higher in the fixed treatment (Fig. 1a; the paper reports no test statistic or effect size for either trend)
- Fixed treatment: the probability of cooperation increased with N_c, the number of the other three members who cooperated in the previous round, both unconditionally and conditional on the participant's own previous action; own previous cooperation shifted the baseline level of cooperation rather than changing the slope on N_c (Fig. 2a)
- Mixed treatment: neither conditional cooperation nor moody conditional cooperation was present (Fig. 2b)
- This differs from previously reported moody conditional cooperation, in which cooperation was flat or decreasing in N_c for participants who had defected; here the slope was positive regardless of the participant's own previous action
- MCC model: the effect of the participant's own previous action (alpha_3) was significantly positive in both treatments (fixed 2.22 [1.83, 2.61]; mixed 2.30 [1.96, 2.65]), but the interaction term alpha_4 was not significant in either (fixed -0.37 [-1.04, 0.30]; mixed -0.16 [-1.03, 0.71]), so classic MCC in the sense of a state-dependent slope was absent
- Sensitivity to others' previous cooperation (alpha_1) was much larger in the fixed than the mixed treatment (CC model: fixed 2.01 [1.71, 2.31] vs mixed 0.16 [-0.21, 0.54]; MCC model: fixed 1.81 [1.30, 2.32] vs mixed 0.32 [-0.25, 0.88])
- Model comparison, fixed treatment (AIC): RE 1898.81 < BM 1901.34 < MCC 2036.63 < CC 2422.88
- Model comparison, mixed treatment (AIC): BM 1521.51 < RE 1610.74 < MCC 1868.70 < CC 2278.79
- MSE, fixed treatment: BM 0.16 [0.15, 0.17] and RE 0.16 [0.15, 0.17] statistically similar to MCC 0.18 [0.17, 0.19], all smaller than CC 0.22 [0.22, 0.23]
- MSE, mixed treatment: BM 0.13 [0.12, 0.14] and RE 0.13 [0.13, 0.14] statistically smaller than MCC 0.16 [0.15, 0.17] and CC 0.20 [0.20, 0.21]
- The estimated Bush-Mosteller reference (aspiration) level fell below the smallest attainable payoff in both treatments (A = -1.60 fixed; A = -40.47 mixed, against a minimum payoff of 0 yen), so under the fitted model participants were satisfied by every outcome and only the magnitude, not the sign, of reinforcement varied with payoff
- The Roth-Erev sensitivity parameter lambda was positive in both treatments (0.07 fixed; 0.10 mixed), i.e. choices tracked previous payoffs rather than being random
- Simulating the fitted BM and RE models reproduced the empirical relationship between cooperation probability and N_c, including the MCC-like separation by own previous action (Supplementary Fig. S3)
- Across participants, mean cooperation in the PDG correlated with mean contribution in the PGG (fixed r = 0.28; mixed r = 0.58)

**Effect sizes:**

- Pearson r = 0.28 (fixed) and r = 0.58 (mixed) for the across-participant correlation between PDG cooperation and PGG contribution. Model fit is reported as log-likelihood, AIC and MSE with 95% confidence intervals (fixed: CC AIC 2422.88 / MSE 0.22 [0.22, 0.23]; MCC 2036.63 / 0.18 [0.17, 0.19]; BM 1901.34 / 0.16 [0.15, 0.17]; RE 1898.81 / 0.16 [0.15, 0.17]. Mixed: CC 2278.79 / 0.20 [0.20, 0.21]; MCC 1868.70 / 0.16 [0.15, 0.17]; BM 1521.51 / 0.13 [0.12, 0.14]; RE 1610.74 / 0.13 [0.13, 0.14]). Parameter estimates for the CC and MCC models carry 95% confidence intervals (Supplementary Table S1); BM and RE estimates are point estimates with no interval. No Cohen's d, eta-squared, R-squared, Bayes factor or odds ratio is reported anywhere in the paper, and no effect size accompanies the time-course or fixed-versus-mixed comparisons.

### Source and target

| Role | Coded value |
|---|---|
| Source type | **joint** - other/group (the three co-players' C/D actions in the previous round; social) and self (one's own action and own realized earning; non-social as a source, although the earning is produced jointly by all four members) [**joint**; social and non-social] |
| Source content | **joint** - action/policy (the co-players' cooperate/defect decisions, which is what the CC and MCC models use; social) and outcome (the participant's own monetary earning in the previous round, which is what the winning Bush-Mosteller and Roth-Erev models actually use; **joint**, since it is determined by all four members' actions) [**joint**; social and non-social] |
| Target type | self - the participant's own propensity to cooperate toward the group [self; non-social as a target, although the action learned about is directed at social partners] |
| Target content | action/policy - the probability of choosing C on the next round, i.e. how much to transfer to the three other group members [social] |

## Algorithmic level

**Winning model:** Reinforcement learning, but which RL model wins depends on treatment. Fixed treatment: Roth-Erev (RE) attraction-score model, lowest AIC 1898.81 (phi = 0.24, lambda = 0.07; 2 free parameters), with Bush-Mosteller essentially tied at AIC 1901.34. Mixed treatment: Bush-Mosteller (BM) aspiration model, lowest AIC 1521.51 (beta = 3.27e-3, A = -40.47, p_1 = 0.32; 3 free parameters). Both RL models beat the MCC model, which beat the CC model, in both treatments; by MSE the RL and MCC models were statistically indistinguishable in the fixed treatment.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Roth-Erev reinforcement learning (payoff-weighted attraction scores q_{j, t} = (1 - phi) q_{j, t-1} + phi r_{t-1} for the taken action and (1 - phi) q_{j, t-1} otherwise, with a logit/softmax choice rule p_t = exp(lambda q_1, t) / [exp(lambda q_0, t) + exp(lambda q_1, t)]) in the fixed treatment; Bush-Mosteller stochastic learning with a fixed aspiration level (stimulus s_{t-1} = tanh[beta (r_{t-1} - A)] driving a bounded multiplicative update of the cooperation probability p_t) in the mixed treatment. Competitors were two descriptive logistic regressions of current on previous behavior (CC and MCC).

**Class:** Payoff-based reinforcement of action propensities without any representation of the partners: value/propensity updating from one's own realized outcome relative to an aspiration level (BM) or accumulated experience (RE), with stochastic action selection. The competing CC and MCC models instead implement direct response-to-others rules with no latent learned state.

**MB / MF / Bayesian:** MF (both winning models are model-free: BM and RE update action propensities from the participant's own realized payoff and contain no representation of the co-players' states or strategies). The competing CC and MCC models are descriptive, not RL.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Bush-Mosteller: beta (sensitivity of the satisfaction stimulus to payoff minus aspiration) = 6.01e-3 fixed, 3.27e-3 mixed; A (fixed reference/aspiration level, in yen) = -1.60 fixed, -40.47 mixed; p_1 (initial cooperation probability) = 0.57 fixed, 0.32 mixed. Roth-Erev: phi (weight on the current payoff relative to past attractions, i.e. recency/memory) = 0.24 fixed, 0.19 mixed; lambda (logit sensitivity of choice to attraction scores) = 0.07 fixed, 0.10 mixed; initial attractions fixed at q_0,1 = q_1,1 = 0. CC: alpha_1 [S] (sensitivity to others' previous cooperation) = 2.01 [1.71, 2.31] fixed, 0.16 [-0.21, 0.54] mixed; alpha_2 (baseline) = -1.19 [-1.36, -1.01] fixed, -0.96 [-1.11, -0.81] mixed. MCC: alpha_1 [S] = 1.81 [1.30, 2.32] fixed, 0.32 [-0.25, 0.88] mixed; alpha_2 = -2.09 [-2.38, -1.80] fixed, -1.85 [-2.08, -1.62] mixed; alpha_3 (own previous action) = 2.22 [1.83, 2.61] fixed, 2.30 [1.96, 2.65] mixed; alpha_4 [S] (interaction of own previous action with others' cooperation) = -0.37 [-1.04, 0.30] fixed, -0.16 [-1.03, 0.71] mixed. Parameters are pooled group-level estimates, one set per treatment; no individual-level values exist. Greek letters written as words for CSV.

**Update rule (LLM generated):**

```text
q_{j, t} = (1 − φ) q_{j, t−1} + φ r_{t−1} (if a_{t−1} = j); q_{j, t} = (1 − φ) q_{j, t−1} (otherwise) (Eq. 8), j = 0, 1; p_t = exp(λ q_{1, t}) / (exp(λ q_{0, t}) + exp(λ q_{1, t})) (Eq. 9) (Methods, 'RE model', p. 8). Bush-Mosteller alternative: s_{t−1} = tanh[β(r_{t−1} − A)] (Eq. 5); p_t = p_{t−1} + (1 − p_{t−1}) s_{t−1} (a_{t−1} = 1 and s_{t−1} ≥ 0), p_{t−1} + p_{t−1} s_{t−1} (a_{t−1} = 1 and s_{t−1} < 0), p_{t−1} − p_{t−1} s_{t−1} (a_{t−1} = 0 and s_{t−1} ≥ 0), p_{t−1} − (1 − p_{t−1}) s_{t−1} (a_{t−1} = 0 and s_{t−1} < 0) (Eq. 6) (Methods, 'BM model', pp. 7-8)
```

**Social term (LLM generated):**

```text
No social term in the RE or BM models: co-players enter only through the participant's own earning r_{t−1} = (defined by Eq. 1 for the PDG). The descriptive CC/MCC competitors use K_{t−1}, the fraction of the three other group members who cooperated: p_t = 1/(1 + exp[−(α_1 K_{t−1} + α_2)]) (Eq. 3); p_t = 1/(1 + exp[−(α_1 K_{t−1} + α_2 + α_3 a_{t−1} + α_4 a_{t−1} K_{t−1})]) (Eq. 4) (Methods, p. 7)
```

**Social parameter(s):** alpha_1 [S] in the CC and MCC models: the weight placed on K_{t-1}, the fraction of the three other group members who cooperated in the previous round. It is the only parameter in the paper that reads others' actions directly, and it is the parameter that distinguishes the fixed treatment (2.01, CI excluding zero) from the mixed treatment (0.16, CI including zero). alpha_4 [S] in the MCC model: the interaction between the participant's own previous action and others' cooperation, i.e. the parameter that encodes moodiness proper; it was not significantly different from zero in either treatment of the PDG. The winning BM and RE models contain no social parameter at all: the social environment enters only through r_{t-1}, the participant's own payoff, which the co-players' choices help determine.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Conditional cooperation (CC) | logistic function of others' previous cooperation, p_t = 1/(1+exp[-(alpha_1 K_{t-1} + alpha_2)]) | 2 | log-likelihood, AIC, MSE |
| Moody conditional cooperation (MCC) | logistic function of others' previous cooperation, own previous action and their interaction, p_t = 1/(1+exp[-(alpha_1 K_{t-1} + alpha_2 + alpha_3 a_{t-1} + alpha_4 a_{t-1} K_{t-1})]) | 4 | log-likelihood, AIC, MSE |
| Bush-Mosteller (BM) reinforcement learning with fixed aspiration | Bush-Mosteller stochastic learning; s_{t-1} = tanh[beta(r_{t-1} - A)] with bounded update of p_t | 3 | log-likelihood, AIC, MSE |
| Roth-Erev (RE) reinforcement learning | attraction-score updating with logit choice | 2 | log-likelihood, AIC, MSE |

**Comparison metric:** Akaike information criterion (AIC = -2 log L + 2k) and mean squared error between observed and predicted cooperation probability, with 95% confidence intervals on the MSE; models compared separately within each treatment.

**Fitting method:** group-level-fit: maximum likelihood estimation on pooled data, one parameter set per treatment (100 participants x 19 rounds = 1,900 decisions per data set, rounds t > 1 only), assuming a Bernoulli likelihood for the binary C/D decision. Optimization used the optim function with the L-BFGS-B method in R 3.0.2. No individual-level or hierarchical fitting.

**Fitted data:** choice behavior (trial-by-trial binary cooperate/defect decisions)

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
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging
- the study is behavioral only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Behavioral economics / Economics

**Method:** behavioural (laboratory economic game, z-Tree, tablet computers over Wi-Fi)

**Population:** Healthy adults; undergraduate students at Hokkaido University, Japan, recruited by e-mail from a participant pool (Mean 18.85 years, SD 0.91; the exact range is not reported)

**Sample size:** N = 200 undergraduates at Hokkaido University, Japan (77 female, 123 male; mean age 18.85, SD 0.91), split into ten subpopulations of 20; 100 participants (five subpopulations) in the fixed treatment and 100 (five subpopulations) in the mixed treatment. Every participant played both the PDG and the PGG in counterbalanced order. 4,000 PDG decisions in total (200 x 20 rounds); 1,900 per treatment entered the likelihood.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no preregistration statement in the main text or supplement)

**Code / repository:** not reported

**Limitations (from the paper):**

- The paper contains no dedicated limitations section, and the Discussion states only two limiting observations, reproduced here: on the discrepancy between the present fixed-versus-mixed cooperation difference and earlier PDG experiments, "The reason for this discrepancy is unclear. It may be due to the different experimental settings such as payoff values, network structure, and the size of the group"
- and on the divergence from a prior study that found directional learning explained PGG behavior, "The difference in the results between the two studies may owe to a large extent to the difference in the methods to assess performances of the models rather than to the different experimental procedures employed in the two studies."

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | general; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model - MEDIUM: the paper does not designate a single winning model for the PDG. RE has the lowest AIC in the fixed treatment and BM in the mixed treatment, and in the fixed treatment the RE-BM gap is 2.5 AIC with identical MSE confidence intervals, so the fixed-treatment designation in particular is weak. model_family and model_class - MEDIUM for the same reason (two different RL families win in the two treatments). model_mb_mf - MEDIUM: the model-free label is my inference from the model equations; the paper never uses model-based/model-free terminology. all_models_tested n_params - MEDIUM: parameter counts are not stated in the paper and were derived by inverting AIC = -2 log L + 2k against the reported log-likelihoods (CC k = 2, MCC k = 4, BM k = 3, RE k = 2 for the PDG), which reproduces the reported AIC values exactly. wc_rule3 - MEDIUM: scored Partial rather than No because simulations are described (Supplementary Fig. S3) but were run with already-fitted parameters, i.e. after fitting rather than before. main_result (declining cooperation, fixed vs mixed difference) - MEDIUM: asserted from figures with no accompanying test statistic or effect size. players - MEDIUM: the paper states groups of four drawn from subpopulations of 20 but does not state whether mixed-treatment reshuffling was constrained to avoid immediate rematching. effect_size - HIGH for what is reported, but note that no standardized effect size of any kind is available for the central behavioral claims.

---

Study ID `4a9e780e639531b96_s1` · [Open this study on the review website](../index.html#paper/horita2017a)
