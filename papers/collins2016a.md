# Collins et al. (2016)

**Cognitive model of trust dynamics predicts human behavior within and between two games of strategic interaction with computerized confederate agents**

Collins, M. G., Juvina, I., & Gluck, K. A. (2016). Cognitive model of trust dynamics predicts human behavior within and between two games of strategic interaction with computerized confederate agents. *Frontiers in Psychology*, *7*, 49. https://doi.org/10.3389/fpsyg.2016.00049

2016 · peer-reviewed journal · [DOI: 10.3389/fpsyg.2016.00049](https://doi.org/10.3389/fpsyg.2016.00049)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** A cognitive architecture reproduced behavior better with an explicit trust state than without one, and that state carried over to a second game while the specific strategies did not. Trust is usefully modeled as a slow-moving internal variable that generalizes across situations even where learned policies do not.

**Research question (LLM generated):** Whether an explicit trust mechanism is needed to reproduce how cooperation develops within a strategic game and carries over to another.

**Study focus (LLM generated):** Trust learning / cooperation learning — how trust develops dynamically during iterated games of strategic interaction (Prisoner's Dilemma and Chicken Game) and mediates transfer of learning between games.

**Task description:** Participants played two sequential 50-round games of strategic interaction (Prisoner's Dilemma and/or Chicken Game) with a computerized confederate agent that used either a Tit-for-Tat or Pavlov-Tit-for-Tat strategy with manipulated trustworthiness (high vs. low). On each round, both players chose to cooperate or defect, earning points based on the payoff matrix.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (confederate agent); joint payoff outcomes from cooperation/defection choices across rounds |
| Target (learns about) | Other (confederate agent); trustworthiness (reactive trust) and trust necessity (proactive trust) |
| f, model | cognitive architecture (ACT-R) |
| θ, parameters | none fitted to this dataset (ACT-R architecture parameters and trust-accumulator settings taken from Juvina et al., 2015) |
| θ, social parameter | Trust accumulator |
| Y, fit to | choice behavior (round-by-round proportions of five outcomes: mutual cooperation, unilateral cooperation, unilateral defection, mutual defection, alternation; plus repetition propensities) |

## Computational level

**Players:** Single agent (participant), dyadic (computerized confederate agent)

**Agent constellation:** Dyadic-interactive (Participant plays iterated Prisoner's Dilemma/Chicken Game against a single computerized confederate agent that also acts each round (Tit-for-Tat/Pavlov-Tit-for-Tat), a live reciprocal two-party exchange.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trust and trustworthiness; Reciprocity; Cooperation, collaboration and coordination

**Agent goal:**

- Prediction: Anticipating whether the confederate agent will cooperate or defect on the next round given the recent history of mutual cooperation, unilateral defection and retaliation.
- Inference: Inferring how trustworthy the agent is (state/learned trust in that specific partner, distinct from dispositional trait trust) from its choice history.
- Evaluation: Utility learning over cooperate/defect options in the ACT-R architecture, with the trust mechanism modulating the accumulated utilities.
- Action / policy: Selecting cooperate or defect each round, including learning to sustain mutual cooperation in PD and asymmetric alternation in Chicken.

**Partner type:** artificial (Preprogrammed 'computerized confederate agents' running Tit-for-Tat or Pavlov-Tit-for-Tat with added randomness and manipulated high/low trustworthiness; participants were aware they played computer agents.)

**Setting:** online

**Stimuli:** Abstract payoff matrices (2x2 games), binary choices (cooperate/defect), point feedback

**Keywords:** cognitive modeling, a priori model prediction, strategic interaction, trust dynamics, transfer of learning, trust, social dilemma

### Main results and effect sizes

- Model with trust mechanism predicted human behavior better than five model variants without trust (r = 0.66, RMSD = 0.19 vs. best variant r = 0.50, RMSD = 0.24)
- State trust was sensitive to confederate strategy (F(1,316) = 11.49, p < 0.05) and trustworthiness (F(1,316) = 73.182, p < 0.05)
- State trust after game 1 predicted cooperation frequency in game 2 (R² = 0.10, β = 0.05, p < 0.01)
- Original model (trust + trust-invest) outperformed reactive-only model (r = 0.66 vs. r = 0.61; Steiger's Z_H = 13.86, p < 0.001)
- No deep transfer effects from PD to CG confirmed in human data (matching model predictions)
- Trait trust was not a significant predictor of cooperation behavior (p > 0.05)

**Effect sizes:**

- Model-human correlation: r = 0.66 (overall), RMSD = 0.19
- State trust predicting cooperation: R² = 0.10, β = 0.05
- Steiger's Z_H = 13.86 (original vs. reactive model)
- Strategy effect on state trust: F(1,316) = 11.49
- Trustworthiness effect on state trust: F(1,316) = 73.182

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (computerized confederate agent playing a strategy) [social] |
| Source content | outcomes (joint payoff outcomes from cooperation/defection choices) [social] |
| Target type | other (confederate agent) [social] |
| Target content | state (mental state; trustworthiness — reactive and proactive trust) [social] |

## Algorithmic level

**Winning model:** ACT-R cognitive model with trust mechanism (IBL + sequence learning + reinforcement learning + dual trust accumulators [trust, trust-invest] + 3 reward functions)

**Family:** cognitive architecture (ACT-R)

**Family, as the paper names it (from the paper):** ACT-R

**Class:** Prediction error learning / trust-based strategy switching (multi-strategy reinforcement learning)

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (reinforcement + belief learning (EWA))

**Parameters** ([S] marks a social parameter):

- Trust accumulator [S]: tracks other player's trustworthiness; increases after mutual cooperation and unilateral defection, decreases after mutual defection and unilateral cooperation. Starting value = 0.
- Trust-invest accumulator [S]: tracks need to establish trust; increases after mutual defection, decreases after unilateral cooperation. Starting value = 0.
- Reward function 1 (trust > 0): P1_n + P2_n - P2_{n-1} (joint payoff minus other's previous payoff)
- Reward function 2 (trust-invest > 0, trust <= 0): P2_n (other player's payoff — proactive trust building)
- Reward function 3 (both <= 0): P1_n - P2_n (own payoff minus other's payoff — selfish)
- ACT-R architecture parameters (activation equations, etc.): values from Juvina et al. (2015), not reported in this paper
- Note: exact parameter values (e.g., accumulator increment/decrement rates) are not reported in this paper; they come from Juvina et al. (2015).

**Social parameter(s):** Trust accumulator [S] — tracks trustworthiness of the other player based on interaction outcomes; Trust-invest accumulator [S] — tracks necessity of proactively building trust with untrustworthy partner

**Social parameter, fitted value:** Trust accumulator = 0

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Trust model (original) | ACT-R cognitive architecture (IBL + RL + trust mechanism) | not specified (architecture-level) | r, RMSD |
| P1_n (own payoff) | ACT-R (IBL + RL, single reward function) | not specified | r, RMSD |
| P1_n - P2_n (competitive) | ACT-R (IBL + RL, single reward function) | not specified | r, RMSD |
| P1_n + P2_n - P2_{n-1} (joint minus previous other) | ACT-R (IBL + RL, single reward function) | not specified | r, RMSD |
| P1_n + P2_n (joint payoff) | ACT-R (IBL + RL, single reward function) | not specified | r, RMSD |
| P2_n (other's payoff) | ACT-R (IBL + RL, single reward function) | not specified | r, RMSD |
| Reactive model (trust accumulator only) | ACT-R (IBL + RL + partial trust mechanism) | not specified | r, RMSD |

**Comparison metric:** Correlation (r) and root mean squared deviation (RMSD) between model predictions and human data across 16 conditions; Steiger's Z-test for comparing correlations

**Fitting method:** simulate-and-compare (model was fit to prior dataset from Juvina et al. 2013; a priori predictions generated for 16 new conditions and compared to human data — predictive validity test, not re-fitting)

**Fitted data:** choice behavior (round-by-round proportions of five outcomes: mutual cooperation, unilateral cooperation, unilateral defection, mutual defection, alternation; plus repetition propensities)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Yes |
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

**Study design:** experiment (game order (PD/CG), confederate strategy (T4T vs PT4T), and confederate trustworthiness (high vs low) across 16 conditions)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 320 (176 male, 144 female; M_age = 36.62, SD_age = 10.67); recruited from Amazon Mechanical Turk; 20 participants per condition (16 conditions)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (model predictions were made publicly available a priori, which is a form of pre-registration of hypotheses, but the study itself does not mention formal preregistration)

**Role of modeling:** characterization (The ACT-R trust mechanism's a-priori predictions reproduced human behavior across strategy/trustworthiness conditions better than model variants lacking a trust mechanism; the manipulated confederate trustworthiness shifted participants' reported state trust.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Others have noted differences in behavioral outcomes between humans playing in pairs with one another and humans playing with deterministic strategies"
- "the games was shortened from 200 to 50 rounds, which limited the experience of the participant with the confederate agent"
- "the participants were paid for performance, whereas in the original study they were paid a fixed amount"
- "We do not claim to have exhausted the full set of simpler models that could explain the empirical data"
- ecological validity limited — model does not account for non-verbal cues or facial expressions

**Future directions (from the paper):**

- Future research should examine the behavior of individuals when playing games of strategic interaction with more complex models, such as the one presented here, rather than simple predetermined strategies.
- A second line of future research is to further improve the ecological validity of the current model by having it take into account non-verbal cues or facial expressions.
- Adding the ability to take in such features could improve the external validity of the model and its possible application to real world scenarios.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM — exact parameter values (accumulator rates, ACT-R parameters) not reported in this paper; deferred to Juvina et al. (2015)
- model_family: MEDIUM — categorized as cognitive architecture; this is not a standard RL/Bayesian model family
- eligibility_flag: MEDIUM — borderline on "uses computational modeling" criterion since model was fit to prior data, not current data; also uses automated social agent
- n_params for all models: LOW — never explicitly stated in the paper
- model_mb_mf: MEDIUM — classified as hybrid based on inference from model description (sequence learning = MB component, utility/reinforcement learning = MF component)

---

Study ID `a21d0e1221204e6a7_s1` · [Open this study on the review website](../index.html#paper/collins2016a)
