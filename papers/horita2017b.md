# Horita et al. (2017), Study 2 of 2

**Reinforcement learning accounts for moody conditional cooperation behavior: experimental results**

Horita, Y., Takezawa, M., Inukai, K., Kita, T., & Masuda, N. (2017). Reinforcement learning accounts for moody conditional cooperation behavior: Experimental results. Scientific Reports, 7, 39275. https://doi.org/10.1038/srep39275

2017 · peer-reviewed journal · [DOI: 10.1038/srep39275](https://doi.org/10.1038/srep39275)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](horita2017a.md) · Study 2

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether moody conditional cooperation is observed in a repeated four-person linear public goods game with continuous contributions and whether reinforcement learning models explain the observed contributions as well as or better than CC/MCC behavioral rules.

**Study focus (LLM generated):** Cooperation learning in a repeated linear public goods game; whether moody conditional cooperation appears in a continuous-contribution public goods setting (reported by the authors as the first such demonstration), and whether payoff-based reinforcement learning describes contributions as well as explicit conditional-cooperation and moody-conditional-cooperation rules or a directional learning rule.

**Task description:** The same 200 undergraduates played 20 rounds of a four-person repeated linear public goods game in which each round they contributed any integer amount x from 0 to 25 out of a 25-yen endowment to a common pool, and the summed contributions were multiplied by 1.6 and divided equally among all four members regardless of what each had given. As in the prisoner's dilemma, group membership was either fixed across all 20 rounds or randomly reshuffled every round, and participants saw the previous-round contributions and earnings of everyone currently in their group.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other/group: the average normalized contribution of the three co-players in the previous round (CC and MCC models); self/world: the participant's own monetary earning in the previous round, jointly determined by all four members' contributions (Bush-Mosteller, Roth-Erev and directional learning models); plus own previous contribution level |
| Target (learns about) | self: one's own contribution propensity (probability of a high contribution, or attraction scores over the 26 possible contribution amounts) on the next round |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_1 (sensitivity to others' previous contribution), alpha_2 (baseline), alpha_3 (own previous contribution), alpha_4 (interaction), σ-squared (Gaussian observation variance); moody conditional cooperation model, fixed treatment. In the mixed treatment the lowest-AIC model was Roth-Erev with 3 parameters (φ, λ, σ-squared). |
| Y, fit to | choice behavior (trial-by-trial contribution amounts, normalized to the 0-1 interval) |

## Computational level

**Players:** Multi-agent, symmetric: four-person groups of real human participants drawn each round from a 20-person subpopulation (participant plus 3 co-players); ten subpopulations of 20 in total

**Agent constellation:** Group

**Topic (LLM generated):** Social exchange; Cooperation, collaboration and coordination; Reciprocity

**Agent goal:**

- Evaluation: Evaluating one's own previous-round earnings relative to an aspiration level (Bush-Mosteller) or updating attraction scores over the 26 possible contribution levels from realized payoffs (Roth-Erev).
- Action / policy: Choosing how much of a 25-yen endowment (0-25) to contribute to the group pool on each round, given the group members' average contribution and one's own contribution in the previous round.

**Partner type:** human (Three real co-participants per round from a 20-person subpopulation, identified by pseudonyms; same group for 20 rounds (fixed) or reshuffled each round (mixed).)

**Setting:** lab

**Stimuli:** Text-based z-Tree decision screens on tablet computers showing each group member under a randomly generated three-letter pseudonym together with that member's previous-round contribution and earnings; contributions and outcomes in Japanese yen; no images, faces or communication

### Main results and effect sizes

- Mean normalized contribution declined over the 20 rounds in both treatments and was consistently higher in the fixed than the mixed treatment (Fig. 1b; the paper reports no test statistic or effect size for either trend)
- Contribution increased with K_{t-1}, the average normalized contribution by the other three members in the previous round, in both treatments (fixed r = 0.55; mixed r = 0.21), i.e. conditional cooperation was present in the PGG regardless of treatment, unlike in the PDG
- Participants who had contributed a lot in the previous round (a_{t-1} > 0.5) contributed more in the current round than those who had contributed little, in both treatments, and the slope on K_{t-1} remained positive for both groups (fixed: high contributors r = 0.42, low contributors r = 0.33; mixed: high r = 0.12, low r = 0.21). The authors describe this as MCC in the PGG, reported for the first time
- MCC model: the effect of the participant's own previous contribution (alpha_3) was significantly positive in both treatments (fixed 2.09 [1.68, 2.49]; mixed 3.24 [2.89, 3.60]); the interaction alpha_4 was significantly positive in the fixed treatment (0.75 [0.03, 1.46]) but not in the mixed treatment (-0.38 [-1.42, 0.66]). The fixed-treatment interaction is the only place in the paper where the moodiness parameter proper reaches significance
- Sensitivity to others' previous contribution (alpha_1) was large in both treatments, unlike in the PDG (CC: fixed 3.25 [2.95, 3.54], mixed 1.81 [1.44, 2.17]; MCC: fixed 1.61 [1.15, 2.07], mixed 1.43 [0.89, 1.96])
- Model comparison, fixed treatment (AIC): MCC 715.01 < RE 744.58 < BM 819.95 < CC 1315.51; the directional learning model was worst at 1832.86
- Model comparison, mixed treatment (AIC): RE -222.07 < BM -217.94 < MCC -159.76 < CC 756.75; the directional learning model was worst at 1257.59
- MSE, fixed treatment: MCC 0.08 [0.08, 0.09], BM 0.09 [0.08, 0.10], RE 0.09 [0.08, 0.09] statistically similar, all smaller than CC 0.12 [0.11, 0.12]; directional learning 0.16 [0.16, 0.17]
- MSE, mixed treatment: MCC, BM and RE all 0.05 [0.05, 0.06], smaller than CC 0.09 [0.08, 0.09]; directional learning 0.12 [0.11, 0.13]
- The estimated Bush-Mosteller reference (aspiration) level again fell at or below the smallest attainable payoff in both treatments (A = 5.07e-4 fixed; A = -23.96 mixed, against a minimum payoff of 0 yen), so under the fitted model participants were satisfied by every outcome
- Simulating the fitted BM and RE models reproduced the empirical relationship between current contribution and K_{t-1}, including the separation by whether the participant had been a high or low contributor (Supplementary Fig. S4); the directional learning model did not
- Across participants, mean contribution in the PGG correlated with mean cooperation in the PDG (fixed r = 0.28; mixed r = 0.58)

**Effect sizes:**

- Pearson r for the dependence of current contribution on others' previous contribution: fixed r = 0.55, mixed r = 0.21 overall; fixed high contributors r = 0.42 and low contributors r = 0.33; mixed high contributors r = 0.12 and low contributors r = 0.21. Pearson r = 0.28 (fixed) and r = 0.58 (mixed) for the across-participant PDG-PGG correlation. Model fit reported as log-likelihood, AIC and MSE with 95% confidence intervals (fixed: CC AIC 1315.51 / MSE 0.12 [0.11, 0.12]; MCC 715.01 / 0.08 [0.08, 0.09]; BM 819.95 / 0.09 [0.08, 0.10]; RE 744.58 / 0.09 [0.08, 0.09]; directional 1832.86 / 0.16 [0.16, 0.17]. Mixed: CC 756.75 / 0.09 [0.08, 0.09]; MCC -159.76 / 0.05 [0.05, 0.06]; BM -217.94 / 0.05 [0.05, 0.06]; RE -222.07 / 0.05 [0.05, 0.06]; directional 1257.59 / 0.12 [0.11, 0.13]). CC and MCC parameters carry 95% confidence intervals; BM, RE and directional learning estimates are point estimates only. No Cohen's d, eta-squared, R-squared, Bayes factor or odds ratio is reported anywhere in the paper.

### Source and target

| Role | Coded value |
|---|---|
| Source type | **joint** - other/group (the three co-players' normalized contributions in the previous round; social) and self (one's own previous contribution and own realized earning; non-social as a source, although the earning is produced jointly by all four members) [**joint**; social and non-social] |
| Source content | **joint** - action/policy (the co-players' contribution amounts, averaged as K_{t-1}, which is what the CC and MCC models use; social) and outcome (the participant's own monetary earning in the previous round, which is what the Bush-Mosteller, Roth-Erev and directional learning models use; **joint**, since it is determined by all four members' contributions) [**joint**; social and non-social] |
| Target type | self - the participant's own contribution propensity toward the group [self; non-social as a target, although the action learned about is directed at social partners] |
| Target content | action/policy - the normalized amount to contribute to the common pool on the next round [social] |

## Algorithmic level

**Winning model:** Treatment-dependent, and the paper's own conclusion is that MCC, BM and RE have similar explanatory power in the PGG while all three beat CC and directional learning. Fixed treatment: the descriptive MCC model had the lowest AIC (715.01; alpha_1 = 1.61, alpha_2 = -2.13, alpha_3 = 2.09, alpha_4 = 0.75, plus an estimated Gaussian variance; 5 free parameters). Mixed treatment: the Roth-Erev reinforcement learning model had the lowest AIC (-222.07; phi = 0.24, lambda = 0.43, plus variance; 3 free parameters), essentially tied with Bush-Mosteller at -217.94. MSE was statistically indistinguishable among MCC, BM and RE in both treatments.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Fixed treatment winner: moody conditional cooperation model, a four-term logistic function of others' previous contribution, own previous contribution and their interaction, p_t = 1/(1+exp[-(alpha_1 K_{t-1} + alpha_2 + alpha_3 a_{t-1} + alpha_4 a_{t-1} K_{t-1})]) with a Gaussian observation model on the realized normalized contribution. Mixed treatment winner: Roth-Erev reinforcement learning over the 26 possible contribution amounts, q_{j, t} = (1 - phi) q_{j, t-1} + phi r_{t-1} for the amount actually chosen and (1 - phi) q_{j, t-1} otherwise, with a softmax over attraction scores and the expected normalized contribution taken as the prediction.

**Class:** Two different functional accounts win in the two treatments. Fixed: a direct response-to-others rule with no latent learned state, in which the current contribution is a function of the partners' and one's own immediately preceding behavior. Mixed: payoff-based reinforcement of action propensities from one's own realized outcome, with no representation of the partners, and stochastic action selection over a graded action space.

**MB / MF / Bayesian:** Mixed across treatments. Fixed treatment: descriptive (the MCC model is a regression-style response rule, not a reinforcement learning model). Mixed treatment: MF (Roth-Erev updates attraction scores from the participant's own realized payoff with no representation of the co-players). The paper's overall conclusion is that the model-free RL accounts and the descriptive MCC account are approximately equivalent in the PGG.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- MCC: alpha_1 [S] (sensitivity to others' previous average contribution) = 1.61 [1.15, 2.07] fixed, 1.43 [0.89, 1.96] mixed; alpha_2 (baseline) = -2.13 [-2.39, -1.88] fixed, -2.52 [-2.72, -2.33] mixed; alpha_3 (own previous contribution) = 2.09 [1.68, 2.49] fixed, 3.24 [2.89, 3.60] mixed; alpha_4 [S] (interaction of own previous contribution with others' contribution, i.e. moodiness) = 0.75 [0.03, 1.46] fixed, -0.38 [-1.42, 0.66] mixed. CC: alpha_1 [S] = 3.25 [2.95, 3.54] fixed, 1.81 [1.44, 2.17] mixed; alpha_2 = -1.69 [-1.86, -1.53] fixed, -1.69 [-1.82, -1.55] mixed. Bush-Mosteller: beta (sensitivity of the satisfaction stimulus to payoff minus aspiration) = 5.55e-3 fixed, 3.09e-3 mixed; A (fixed aspiration level, yen) = 5.07e-4 fixed, -23.96 mixed; X (threshold normalized contribution above which a contribution counts as cooperative) = 0.50 in both; p_1 (initial cooperation probability) = 0.56 fixed, 0.30 mixed. Roth-Erev: phi (recency weight on the current payoff) = 0.28 fixed, 0.24 mixed; lambda (softmax sensitivity to attraction scores) = 0.24 fixed, 0.43 mixed; initial attractions fixed at zero for all 26 actions. Directional learning: beta = 2.95e-3 fixed, 1.14e-3 mixed; A = 24.91 fixed, 15.00 mixed; p_1 = 0.43 fixed, 0.03 mixed. Every model also has an estimated Gaussian variance sigma-squared for the continuous contribution, whose fitted value is not reported. Parameters are pooled group-level estimates, one set per treatment; no individual-level values exist. Greek letters written as words for CSV.

**Update rule (LLM generated):**

```text
q_{j, t} = (1 − φ) q_{j, t−1} + φ r_{t−1} (if a_{t−1} = y_j); q_{j, t} = (1 − φ) q_{j, t−1} (otherwise) (Eq. 10), j = 0, 1, ..., 25; p_{j, t} = exp(λ q_{j, t}) / Σ_{k=0}^{y} exp(λ q_{k, t}) (Eq. 11); expected normalized contribution p_t = Σ_j (y_j / y) p_{j, t} (Methods, 'RE model', p. 8). Bush-Mosteller alternative for the PGG: Eq. 7 with threshold X on the contribution (Methods, p. 8)
```

**Social term (LLM generated):**

```text
No social term in the RE or BM models: co-players enter only through the participant's own earning r_{t−1} (Eq. 2 for the PGG). The descriptive CC/MCC competitors use K_{t−1}, the average normalized contribution of the three others: Eqs. 3-4 (Methods, p. 7)
```

**Social parameter(s):** alpha_1 [S] in the CC and MCC models: the weight on K_{t-1}, the average normalized contribution of the three other group members in the previous round. Unlike in the PDG, it is clearly positive in both treatments here (MCC: 1.61 fixed, 1.43 mixed), which is the paper's evidence that conditional cooperation survives partner reshuffling in the public goods game. alpha_4 [S] in the MCC model: the interaction of own previous contribution with others' contribution, the parameter encoding moodiness proper; it is significantly positive only in the fixed treatment of the PGG (0.75 [0.03, 1.46]), the single instance of a significant moodiness parameter in the whole paper. The BM, RE and directional learning models contain no social parameter: the co-players enter only through the participant's own payoff r_{t-1}.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Conditional cooperation (CC) | logistic function of others' previous average contribution, with Gaussian observation noise | 3 | log-likelihood, AIC, MSE |
| Moody conditional cooperation (MCC) | logistic function of others' previous contribution, own previous contribution and their interaction, with Gaussian observation noise | 5 | log-likelihood, AIC, MSE |
| Bush-Mosteller (BM) reinforcement learning with fixed aspiration and a high/low contribution threshold X | Bush-Mosteller stochastic learning; s_{t-1} = tanh[beta(r_{t-1} - A)] with bounded update of p_t, contributions above or below threshold X treated as cooperative or defective | 5 | log-likelihood, AIC, MSE |
| Roth-Erev (RE) reinforcement learning over 26 contribution amounts | attraction-score updating with softmax over the full action set | 3 | log-likelihood, AIC, MSE |
| Directional learning | Bush-Mosteller stimulus applied to the direction of the previous change in contribution (increase if the last increase was satisfying, decrease otherwise) | 4 | log-likelihood, AIC, MSE |

**Comparison metric:** Akaike information criterion (AIC = -2 log L + 2k) and mean squared error between observed and predicted normalized contribution, with 95% confidence intervals on the MSE; models compared separately within each treatment. The likelihood assumed a Gaussian distribution on the realized normalized contribution, with the variance estimated as an additional free parameter.

**Fitting method:** group-level-fit: maximum likelihood estimation on pooled data, one parameter set per treatment (100 participants x 19 rounds = 1,900 decisions per data set, rounds t > 1 only), assuming a Gaussian likelihood on the realized normalized contribution with an additionally estimated variance. Optimization used the optim function with the L-BFGS-B method in R 3.0.2. No individual-level or hierarchical fitting.

**Fitted data:** choice behavior (trial-by-trial contribution amounts, normalized to the 0-1 interval)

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

**Sample size:** N = 200 undergraduates at Hokkaido University, Japan (77 female, 123 male; mean age 18.85, SD 0.91), split into ten subpopulations of 20; 100 participants (five subpopulations) in the fixed treatment and 100 (five subpopulations) in the mixed treatment. The same participants as row 1; every participant played both the PGG and the PDG in counterbalanced order. 4,000 PGG decisions in total (200 x 20 rounds); 1,900 per treatment entered the likelihood.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no preregistration statement in the main text or supplement)

**Code / repository:** not reported

**Limitations (from the paper):**

- The paper contains no dedicated limitations section, and the Discussion states only two limiting observations, reproduced here: on the discrepancy between the present fixed-versus-mixed cooperation difference and earlier PDG experiments, "The reason for this discrepancy is unclear. It may be due to the different experimental settings such as payoff values, network structure, and the size of the group"
- and on the divergence from Burton-Chellew, Nax and West (2015), who found directional learning explained PGG behavior whereas here it fitted worst, "The difference in the results between the two studies may owe to a large extent to the difference in the methods to assess performances of the models rather than to the different experimental procedures employed in the two studies."

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model, model_family, model_class, model_mb_mf - MEDIUM to LOW: the paper explicitly declines to name a single winner for the PGG, concluding that MCC, BM and RE have similar explanatory power. The AIC-lowest model differs by treatment (MCC in fixed, RE in mixed) and belongs to a different class in each, so these four fields necessarily report two answers. all_models_tested n_params - MEDIUM: parameter counts are not stated in the paper and were derived by inverting AIC = -2 log L + 2k against the reported log-likelihoods (CC k = 3, MCC k = 5, BM k = 5, RE k = 3, directional k = 4 for the PGG, each including the estimated Gaussian variance), which reproduces the reported AIC values exactly. model_params (BM threshold X) - LOW: reported as 0.50 in both treatments with no statement of whether it was estimated or fixed; the AIC arithmetic implies it was counted as free. model_params (sigma-squared) - MEDIUM: the paper states the variance was estimated but never reports its value. wc_rule3 - MEDIUM: scored Partial rather than No because simulations are described (Supplementary Fig. S4) but were run with already-fitted parameters. main_result (declining contribution, fixed vs mixed difference) - MEDIUM: asserted from figures with no accompanying test statistic. main_result (correlations by contributor group) - MEDIUM: computed on data binned into four bands of K_{t-1}, and the binning boundaries are not specified.

---

Study ID `4a9e780e639531b96_s2` · [Open this study on the review website](../index.html#paper/horita2017b)
