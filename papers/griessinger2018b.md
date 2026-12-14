# Griessinger et al. (2018), Study 2 of 2

**The computation of strategic learning in repeated social competitive interactions: Learning sophistication, reward attractor points and strategic asymmetry (Experiment 3: human vs computerized agents)**

Griessinger, T., Coricelli, G., & Khamassi, M. (2018). The computation of strategic learning in repeated social competitive interactions: Learning sophistication, reward attractor points and strategic asymmetry [Preprint]. bioRxiv. https://doi.org/10.1101/346155

2018 · preprint · [DOI: 10.1101/346155](https://doi.org/10.1101/346155)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](griessinger2018a.md) · Study 2

Tags: preprint, behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether, when the opponent's strategic sophistication is experimentally controlled with computerized agents, participants in the disadvantaged role are constrained by their own strategic learning level while those in the advantaged role are affected by the opponent's sophistication.

**Study focus (LLM generated):** Strategic learning sophistication against opponents of experimentally controlled sophistication; whether the disadvantaged role is bounded by its own learning capacity while the advantaged role tracks the opponent's

**Task description:** Using the identical game, trial structure and timing as Experiment 2, participants were randomly assigned to Player 1 or Player 2 and played two blocks of 100 rounds against two computerized learning agents in random order: a low-sophistication fictitious-play agent and a high-sophistication Influence agent, parameterized with the average best-fitting values from Experiment 2. Participants also completed 2-back and 3-back working-memory tasks at the end of the session.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | computerized opponent's revealed choices and own jointly determined monetary payoffs |
| Target (learns about) | computerized opponent's action policy and, at higher sophistication, its own belief-updating process and the influence of one's own past actions on it |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | Influence model: λ (weight of the second-order fictitious update), η; any further parameters are specified only in the unavailable Text S1 |
| Y, fit to | choice behavior (binary action sequences over 2 x 100 trials per subject) |

## Computational level

**Players:** Single agent (participant), dyadic; opponent was a computerized learning agent, one low-SL (fictitious play) and one high-SL (Influence) per participant across the two blocks

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Learning strategies, modalities and selection; Competition; Strategic and recursive reasoning; Strategy arbitration and selection

**Agent goal:**

- Prediction: Predicting the opponent's next action (probability of each of the opponent's two choices) from the history of play, at increasing orders of sophistication (fictitious play, Influence model).
- Inference: Inferring the opponent's choice policy and, at the highest sophistication level, the opponent's own belief-updating process and how it is influenced by the participant's past actions.
- Action / policy: Selecting on each round which of two actions to play so as to best respond to the predicted opponent action and maximize own points, with deviation from the mixed-strategy Nash equilibrium as the outcome measure.
- Simulation / planning: In the Influence model, computing how one's own past choices shift the opponent's beliefs about oneself (second-order fictitious play) in order to anticipate and exploit the opponent's adaptation.

**Partner type:** artificial (Two computerized learning agents, a low-sophistication fictitious-play agent and a high-sophistication Influence agent parameterized with the average best-fitting values from the human-human experiment, played in random order; the paper describes the computer opponent as 'instructed' (participants were told they played a computer).)

**Setting:** lab

**Stimuli:** Two luminance-controlled colored circles standing for the two game actions; outcome screen showing the payoff matrix with the joint-choice cell highlighted and points won in turquoise; monetary points

### Main results and effect sizes

- Player 1 participants won more points (t(142)=8.5298) and played closer to the mixed-strategy equilibrium (t(142)=-4.5144) than Player 2, replicating Experiment 2
- The distribution and gradient of strategic learning levels across the population replicated Experiment 2, with no difference in SL between the two roles and no effect of the opponent encountered (ANOVA n.s.)
- Among high-SL subjects, Player 1s showed a higher SL level against algorithms than against humans in Experiment 2 (relative fit of 2-Inf: U(66)=233, Z=4.2082; lambda: U(66)=368, Z=2.5495); no performance difference between experiments for either role
- Player 2 was again more consistent in SL class across opponents than Player 1 (0.84 vs 0.57; Fisher exact N=58, p=0.0259)
- Only Player 1's behavior was modulated by the opponent's sophistication: closer to equilibrium and more points won against the low-SL agent than the high-SL agent; no such difference for Player 2
- Choice accuracy on the high-payoff action was higher against the low-SL than the high-SL opponent for both roles, more strongly for Player 1 (d=1.1909) than Player 2 (d=0.7633)
- Player 1 still out-earned even the high-SL agent (t(70)=2.7833)
- GLMs replicated the asymmetry: Player 1's deviation from equilibrium and performance were driven by the opponent's level (and, unlike Experiment 2, partly by their own SL level); Player 2's behavior was modulated only by their own SL level
- Weak evidence that high-SL Player 2s had better working memory, only against the high-SL opponent (2-back accuracy t(33)=2.2047, high SL 75.4% (SD 9.5) vs low SL 69.9% (SD 8.9); 3-back accuracy t(33)=1.7420, n.s.; 3-back RT t(33)=2.2999)

**Effect sizes:**

- Cohen's d=1.1909 (Player 1) and d=0.7633 (Player 2) for choice accuracy against low- vs high-SL opponents (Fig. 6C). All other comparisons are reported as t, U/Z or Fisher exact statistics with p-values only; no other d, r, eta-squared, R-squared, BF or OR is given.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (opponent), but the opponent is an instructed algorithm, so the source is an automated agent rather than a human; also self (own past actions) - **joint** (payoff on each trial is produced jointly by participant and agent choices) [social/non-social - borderline] |
| Source content | action/policy (opponent's revealed choice) together with outcome (own jointly determined payoff) - **joint** [social/non-social - borderline] |
| Target type | other (the computerized opponent, explicitly disclosed as a computer) [social/non-social - borderline] |
| Target content | action/policy (the agent's probability distribution over actions, and at higher sophistication the agent's own belief-updating process). For participants best fitted by the SL0 reinforcement model the target is non-social: self, own action values. [social/non-social - borderline] |

## Algorithmic level

**Winning model:** No single winning model: strategic learning level was again read off the individual best model, with the same distribution and SL gradient as Experiment 2 (Fig. S8, in the unavailable Text S1). The Influence model (second-order fictitious play; lambda [S], eta) and its second-order variant (2-Inf) are the high-SL models; comparison indices used were the relative fit of 2-Inf and the fitted lambda.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Hampton-type Influence model (second-order fictitious play) and its higher-order variant (2-Inf); comparison set spans Q-learning (Rescorla-Wagner-type value update) and fictitious play (belief updating over opponent choice frequencies)

**Class:** higher-order (strategic) belief formation with best response, contrasted against prediction error learning; individual best model used as a graded index of learning sophistication

**MB / MF / Bayesian:** High-SL models are model-based (belief-based); the comparison set spans MF (Q-learning) through MB belief-based models of increasing order.

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- Influence model: lambda [S] (weight of the second-order fictitious update; range 0-1), eta (range 0-1; definition only in Text S1). The two computerized opponents were parameterized with the average best-fitting values obtained in Experiment 2, but those average values are NOT reported in the main text. No fitted parameter values for the human participants are reported either.

**Social parameter(s):** lambda [S] - weight of the second-order (influence) belief update, the continuous index of strategic learning sophistication; also used to set the sophistication of the two computerized opponents (low-SL fictitious play vs high-SL Influence)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Q-learning (SL0, reinforcement) | Q-learning / Rescorla-Wagner-type value update |   | not reported in main text |
| Fictitious play (SL1) | Belief updating over opponent choice frequencies with best response |   | not reported in main text |
| Influence model (SL2) | Second-order fictitious play (Hampton et al., 2008) |   | not reported in main text |
| Second-order Influence model (2-Inf, SL2+) | Third-order fictitious play (opponent also modeled as an influence learner) |   | not reported in main text |

**Comparison metric:** Not reported in the main text. As in Experiment 2, an 'individual best model' and a 'relative fit' index (relative fit of 2-Inf) were computed but the criterion is never named. Details are in Text S1, which is unavailable.

**Fitting method:** individual-level-fit (models fitted to each subject's choice series in each block); combined with simulate-and-compare (agents of varying SL were simulated against the two opponent algorithms before the experiment to confirm the design would produce the predicted selective effect, Fig. S7)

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

**Method:** behavioural (in-lab human vs computerized agent), plus 2-back and 3-back working-memory tasks

**Population:** healthy adults (university students, general population volunteers) (18-30)

**Sample size:** N=76 (36 male, 40 female; ages 18-30), students at the University of Trento, Italy, split across the two roles and each playing two blocks of 100 trials against a low-SL and a high-SL algorithm. Reported dfs are inconsistent with N=76: t(142) implies 72 subjects analysed, Fisher exact N=58, U(66) and t(70) and t(33) imply further subsets. No attrition or exclusion criteria are stated.

**Publication type:** preprint

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- our computational approach was meant to measure the overall level of strategic learning sophistication embedded in individual choice series, and does not allow to track local changes in strategy
- in our two experiments most of the subjects did engage in a rudimentary form of belief-learning which does not reject the hypothesis that parts of a subject's learning mechanisms may be with low sophistication (model-free)
- In this experiment however, Players 1's behavior seems to have been influenced not only by the level of the opponent but also by their own strategic learning engagement ... This effect could be due to the constrain our design added on their opponent's behavior
- Albeit weak, this effect suggests that the subjects playing in the disadvantageous role might be cognitively constrained in their higher engagement in strategic learning when confronted to a highly sophisticated learner
- If our study did not allow to directly test this hypothesis [social preferences bending utility functions], we still observed a higher strategic engagement in advantaged subjects capable of high strategic learning when confronted to an algorithm compared to another human
- even if our experimental setting did not allow further investigation of the phenomenon [leader-follower dynamics]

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

- model_comparison_metric (never named) - LOW; all_models_tested (n_params, metrics and whether the full extended set was refitted here are all unstated) - LOW; model_params (eta undefined, no choice rule, no fitted values, opponent parameter values not reported) - LOW; how_model_fit (Bayesian/slice-sampling inferred from the Acknowledgments) - MEDIUM; wc_rule8 Partial (design predictions were simulated in advance, Fig. S7, and matched the data, but no posterior predictive check on fitted parameters is described) - MEDIUM; wc_rule10 Partial (full statistics reported, data/code only promised) - MEDIUM; sample_size (analysed N unclear; dfs inconsistent with N=76) - MEDIUM; the main_result item on higher SL against algorithms - LOW as a causal claim, since it is a between-sample comparison across sites; learning_mode social tagging (opponent is a disclosed algorithm) - flagged deliberately, HIGH confidence that it is automated

---

Study ID `5b7394ce8c05c7fdc_s3` · [Open this study on the review website](../index.html#paper/griessinger2018b)
