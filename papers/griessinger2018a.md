# Griessinger et al. (2018), Study 1 of 2

**The computation of strategic learning in repeated social competitive interactions: Learning sophistication, reward attractor points and strategic asymmetry (Experiment 2: human vs human)**

Griessinger, T., Coricelli, G., & Khamassi, M. (2018). The computation of strategic learning in repeated social competitive interactions: Learning sophistication, reward attractor points and strategic asymmetry [Preprint]. bioRxiv. https://doi.org/10.1101/346155

2018 · preprint · [DOI: 10.1101/346155](https://doi.org/10.1101/346155)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](griessinger2018b.md)

Tags: preprint, behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether maximizing earnings in a strategically asymmetric repeated competitive game requires shifting from reward-based to sophisticated belief-based learning, and how individual strategic learning level interacts with the game's payoff structure to explain deviation from equilibrium and the earnings asymmetry between roles.

**Study focus (LLM generated):** Strategic learning sophistication in repeated human-human competitive interaction; how individual level of belief-based (strategic) learning drives convergence to the mixed-strategy Nash equilibrium and determines who can overcome a structural strategic disadvantage

**Task description:** Pairs of anonymous participants repeatedly played a 2x2 asymmetric competitive game for money, each fixed in one of two roles (Player 1 or Player 2) whose payoff matrix was symmetric in expected equilibrium payoff but placed the highest-rewarded action in conflict with the equilibrium prescription for Player 2 only. Each participant played two blocks of 100 rounds against two different human opponents, seeing on every trial the payoff-matrix cell corresponding to both players' choices and the points won.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | human opponent's revealed choices and own jointly determined monetary payoffs |
| Target (learns about) | opponent's action policy (choice probability distribution) and, at higher sophistication, the opponent's own learning process and the influence of one's own past actions on it |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | Influence model: λ (weight of the second-order fictitious update), η; any further parameters (e.g. choice temperature) are specified only in the unavailable Text S1 |
| Y, fit to | choice behavior (binary action sequences over 2 x 100 trials per subject) |

## Computational level

**Players:** Multi-agent (dyad), asymmetric roles; each participant was randomly assigned to Player 1 or Player 2 and played two different anonymous human opponents drawn from the opposite role, one per block

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Learning strategies, modalities and selection; Competition; Strategic and recursive reasoning; Strategy arbitration and selection

**Agent goal:**

- Prediction: Predicting the opponent's next action (probability of each of the opponent's two choices) from the history of play, at increasing orders of sophistication (fictitious play, Influence model).
- Inference: Inferring the opponent's choice policy and, at the highest sophistication level, the opponent's own belief-updating process and how it is influenced by the participant's past actions.
- Action / policy: Selecting on each round which of two actions to play so as to best respond to the predicted opponent action and maximize own points, with deviation from the mixed-strategy Nash equilibrium as the outcome measure.
- Simulation / planning: In the Influence model, computing how one's own past choices shift the opponent's beliefs about oneself (second-order fictitious play) in order to anticipate and exploit the opponent's adaptation.

**Partner type:** human (Two different anonymous human participants assigned to the opposite role, one per block of 100 rounds, with simultaneous choice feedback to both players.)

**Setting:** lab

**Stimuli:** Two luminance-controlled colored circles standing for the two game actions (colors randomly drawn from four and fixed across blocks for a pair); outcome screen showing the payoff matrix with the joint-choice cell highlighted and points won in turquoise; monetary points convertible to euros

### Main results and effect sizes

- Player 1 participants earned more than Player 2 across both blocks (B1: t(48.3)=4.396; B2: t(54.10)=3.894); only 15% of Player 2s out-earned their opponent
- Both roles deviated from the mixed-strategy equilibrium, Player 2 more so (P1 B1 P(a)=0.399 (SD 0.065), B2 P(a)=0.391 (SD 0.070); P2 B1 P(A)=0.482 (SD 0.098), B2 P(A)=0.448 (SD 0.097); MSNE prescribes p(a)=1/3): B1 t(54.09)=3.935; B2 t(62)=2.696
- Individual best model was heterogeneous: about half of subjects best fitted by the Influence model (SL2), about one third by lower-sophistication models, fewer than 10% by the reinforcement model
- Relative fit of the Influence model correlated with its fitted lambda (B1 r=0.7534; B2 r=0.7535)
- The two roles did not differ in strategic learning level, by relative fit (Kolmogorov-Smirnov D(126)=0.2031; Mann-Whitney U(126)=1682, Z=1.7418) or by lambda (D(126)=0.1719; U(126)=2036, Z=0.0548), nor in switch frequency (U(126)=1986.5, Z=0.2913)
- Player 2's strategic learning level was negatively correlated with deviation from the equilibrium (r=-0.6455) and predicted a smaller point gap to the opponent, but not higher absolute earnings
- Player 1's deviation from equilibrium was unrelated to their own strategic learning level (r=-0.0396) and instead tracked their opponent's (r=0.49403); a higher-SL opponent lowered Player 1's absolute (r=-0.5826) and relative (r=-0.4650) performance, while Player 1's advantage over the opponent's SL predicted higher relative earnings (r=0.4380)
- Player 2's SL level correlated with how often they switched action across trials (r=0.3419)
- Player 2's SL level was far more stable across the two opponents than Player 1's (89% vs 59% same low/high class, Fisher exact N=49, p=0.0269; across-block SL correlation P2 r=0.7171, P1 r=-0.0781)
- Only Player 1 sped up in the second block (P1 t(62)=2.7102; P2 t(62)=1.9009, n.s.)
- CRT score was higher in high-SL subjects in block 1 only (U(62)=313.5, Z=2.7678; r=0.2572); within roles this held for Player 1 only (CRT U(30)=54, Z=2.8891; Raven U(30)=62, Z=2.5389; Tower of London t(25)=2.0675 and difficult condition U(25)=46, Z=2.3271). No cognitive-task correlate of Player 2's SL level was found
- Strategic reasoning in separate one-shot games (equilibrium play in dominance-solvable-other games) correlated with Player 2's proximity to equilibrium in block 1 (r=-0.3822; B2 r=-0.3078 n.s.), strongest in the first 10 trials (r=-0.5647); alternative strategic-reasoning indices gave r=-0.5034 and r=-0.6853. No correlation with dominance-solvable-self games, and no population-level mapping between strategic reasoning and strategic learning

**Effect sizes:**

- Correlation coefficients as listed in main_result (r from -0.6853 to 0.7535). No Cohen's d, eta-squared, R-squared, BF or OR is reported for this experiment; group comparisons are given as t, F, U/Z, D and Fisher exact statistics only.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (anonymous human opponent) and self (own past actions) - **joint** (the outcome on each trial is produced jointly by both players' choices) [social] |
| Source content | action/policy (opponent's revealed choice) together with outcome (own payoff, jointly determined) - **joint** [social] |
| Target type | other (the human opponent) [social] |
| Target content | action/policy (the opponent's probability distribution over the two actions, and at the highest sophistication level the opponent's own belief-updating process, i.e. the influence of one's own past actions on the opponent's choices). For participants best fitted by the SL0 reinforcement model the target is instead non-social: self, own action values. [social] |

## Algorithmic level

**Winning model:** No single winning model: strategic learning level was read off the individual best model. At the population level the Influence model (second-order fictitious play; lambda [S], eta) fit best; at the individual level ~50% Influence, ~1/3 fictitious play, <10% Q-learning. In an extended comparison, more than a third of Influence-best subjects were better fitted by a second-order Influence model (2-Inf, higher SL still).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Hampton-type Influence model (second-order fictitious play) as the population-best; comparison set spans Q-learning (Rescorla-Wagner-type value update) and fictitious play (belief updating over opponent choice frequencies), plus an extended set of variants including a 2-Inf model

**Class:** higher-order (strategic) belief formation with best response, contrasted against prediction error learning; individual best model used as a graded index of learning sophistication

**MB / MF / Bayesian:** Winning/population-best model is model-based (belief-based); the comparison set spans MF (Q-learning) through MB belief-based models of increasing order.

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- Influence model: lambda [S] (weight of the second-order fictitious update, i.e. the influence of one's own past actions on the opponent's action probability; range 0-1, 0 = pure fictitious play, 1 = full influence), eta (range 0-1; definition given only in Text S1). Q-learning and fictitious play parameters are not enumerated in the main text and no choice-rule (e.g. softmax inverse temperature) is specified. NO fitted parameter values, means or SDs are reported anywhere in the main text; lambda is used only as a continuous individual-difference index.

**Social parameter(s):** lambda [S] - weight of the second-order (influence) belief update, i.e. the extent to which the participant represents the opponent as a learner whose choices are shaped by the participant's own past actions. Used throughout as the continuous index of strategic learning sophistication (SL), alongside the relative model fit of the Influence / 2-Inf model versus the reinforcement model.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Q-learning (SL0, reinforcement) | Q-learning / Rescorla-Wagner-type value update |   | not reported in main text |
| Fictitious play (SL1) | Belief updating over opponent choice frequencies with best response |   | not reported in main text |
| Influence model (SL2) | Second-order fictitious play (Hampton et al., 2008) |   | not reported in main text |
| Second-order Influence model (2-Inf, SL2+) | Third-order fictitious play (opponent also modeled as an influence learner) |   | not reported in main text |
| Unspecified additional variants of the Reinforcement and Belief-Based models | not specified in main text |   | not reported in main text |

**Comparison metric:** Not reported in the main text. Models were compared per subject to yield an 'Individual Best Model' and a continuous 'relative fit' index, but the criterion (BIC, AIC, LOOIC, exceedance probability, cross-validation) is never named; BIC and AIC do not appear anywhere in the text. The authors acknowledge use of a slice-sampling optimization toolbox (Drugowitsch), implying Bayesian/MCMC estimation, but state this only in the Acknowledgments. Details are in Text S1, which is unavailable.

**Fitting method:** individual-level-fit (three models fitted separately to each subject's choice series in each of the two blocks, blocks fitted independently); combined with simulate-and-compare (the Experiment 1 simulations were re-analyzed with the same pipeline and reproduced the behavioral asymmetry, Fig. S6)

**Fitted data:** choice behavior (binary action sequences over 2 x 100 trials per subject)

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
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Behavioral economics / Economics

**Method:** behavioural (in-lab dyadic human-human interaction, plus a separate session of cognitive tasks a week later: CRT, Raven, Tower of London, working memory, and a set of one-shot 2x2 games)

**Population:** healthy adults (university students, general population volunteers) (mean 27.1, SD 9.4 (exact range not reported))

**Sample size:** N=64 (29 male, 35 female; age 27.1 +/- 9.4), students at University of Lyon 1, France; 32 per role, each playing two blocks of 100 trials against two different opponents (128 subject-blocks; U tests report df 126). Analyses of cross-block consistency report Fisher exact N=49 and cognitive-task comparisons U(30)/U(25)/t(25), implying unstated exclusions or missing data; no attrition or exclusion criteria are given.

**Publication type:** preprint

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- our computational approach was meant to measure the overall level of strategic learning sophistication embedded in individual choice series, and does not allow to track local changes in strategy
- in our two experiments most of the subjects did engage in a rudimentary form of belief-learning which does not reject the hypothesis that parts of a subject's learning mechanisms may be with low sophistication (model-free)
- our analysis suggests that the SL level might have been under-estimated since more than one third of the subjects previously best fitted by the Influence were better fitted by a 2nd order version of the model
- If our study did not allow to directly test this hypothesis [heterogeneity in best response / social preferences bending utility functions], we still observed a higher strategic engagement in advantaged subjects capable of high strategic learning when confronted to an algorithm compared to another human
- even if our experimental setting did not allow further investigation of the phenomenon [leader-follower dynamics], it seems clear that the SL level of subjects in the disadvantageous position drove the interaction
- This hypothesis appears promising to us ... and therefore calls for proper testing in laboratory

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

- model_comparison_metric (never named in the main text; inferred to exist only from references to 'relative fit' and 'individual best model') - LOW; all_models_tested (n_params and metrics unknown; the extended variant set is unnamed) - LOW; model_params (eta undefined, no choice rule stated, no fitted values) - LOW; model_family for the reinforcement agent (described only as 'a simple reinforcement algorithm learning only from the outcomes obtained through its past choices'; Q-learning label taken from the paper's own Fig. 2 caption) - HIGH for the label, MEDIUM for the Rescorla-Wagner form; how_model_fit (Bayesian/slice-sampling inferred from the Acknowledgments, not from a Methods statement) - MEDIUM; wc_rule8 Partial (model-derived predictions from Experiment 1 were compared against the observed data pattern and the same analyses were re-run on simulated data, Fig. S6, but no posterior predictive check on fitted parameters is described) - MEDIUM; wc_rule10 Partial (statistics reported in full, but data/code only promised at a bare zenodo.org URL 'upon publication') - MEDIUM; sample_size (analysed N is unclear; reported dfs are inconsistent with N=64) - MEDIUM; effect_size (only r values and test statistics; no d) - HIGH that none are given

---

Study ID `5b7394ce8c05c7fdc_s2` · [Open this study on the review website](../index.html#paper/griessinger2018a)
