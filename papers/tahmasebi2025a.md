# Tahmasebi et al. (2025)

**Disentangling Model-Based and Model-Free Moral Learning**

Tahmasebi, Z., Maier, M., Cheung, V., Cushman, F., & Lieder, F. (2025). Disentangling model-based and model-free moral learning. In D. Barner, N. R. Bramley, A. Ruggeri, & C. M. Walker (Eds.), Proceedings of the 47th Annual Conference of the Cognitive Science Society (pp. 1268-1274). Cognitive Science Society. https://escholarship.org/uc/item/8p05c23f

2025 · peer-reviewed conference proceedings (Proceedings of the 47th Annual Conference of the Cognitive Science Society, 2025; CC BY)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 7

Tags: preregistered, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether people learn which moral decision strategy (cost-benefit reasoning versus following moral rules) to rely on through model-based learning, model-free learning, or a mixture of both, as tested with a moral-dilemma adaptation of the two-step task.

**Study focus (LLM generated):** Whether moral learning from the consequences of past decisions is model-based, model-free, or a mixture of both, tested with a novel adaptation of the Daw et al. (2011) two-step task in which the first-stage decision is itself a moral dilemma between following a moral rule and cost-benefit reasoning.

**Task description:** On each of 125 trials participants imagined being a railroad employee who had to divert a runaway wagon either onto a closed track where a colleague was working (the CBR option: fewer expected deaths but disobeying an authority's rule) or into a city water reservoir (the rule option: obeying 'do not kill' and the track-closure rule but risking a disease outbreak in ~100 people). Each first-stage choice led with 70% probability to the intended second-stage state and with 30% probability to the other ('system error'), and each second-stage state produced a good or bad outcome with probabilities drifting according to a Gaussian random walk.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; the good vs. bad consequences of one's own repeated moral choices, together with the observed common/rare transition to the second-stage state. |
| Target (learns about) | Self; whether to rely on the moral rule or on cost-benefit reasoning, and (in the model-based component) the values of the two second-stage states. |
| f, model | hybrid model-based and model-free |
| θ, parameters | α (learning rate), w (model-based weight), τ (inverse temperature); initial V and Q_MF values given Normal(0, 1) priors |
| Y, fit to | choice behavior (trial-by-trial first-stage binary choice between the CBR option and the rule option, together with the observed transition type and binary outcome) |

## Computational level

**Players:** Single agent (participant); no interaction partner. Targets are depicted, non-present third parties (a colleague and city residents).

**Agent constellation:** Individual

**Topic (LLM generated):** Affective, moral and prosocial learning; Learning strategies, modalities and selection; Uncertainty and change; Moral learning; Harm and harm avoidance; Strategy arbitration and selection; Uncertainty and change

**Agent goal:**

- Prediction: Predicting the moral value (good vs bad consequences) of relying on cost-benefit reasoning versus the moral rule, updated by a moral prediction error (Equations 1-2), and in the model-based component predicting the values of the two second-stage states.
- Evaluation: Evaluating the two decision strategies (rule vs CBR) by their learned Q-values and, in the model-based system, by combining state values with the known 70/30 transition structure (Equation 3).
- Action / policy: Choosing on each of 125 trials whether to divert the wagon to the reservoir (rule option) or the closed track with the colleague (CBR option), following a weighted mix of MB and MF values.

**Partner type:** none (No social counterpart; the participant acts alone as a railroad employee. The colleague on the closed track and the city residents are depicted, non-present third parties who never act.)

**Setting:** online

**Stimuli:** A single recurring text-and-image trolley-type moral dilemma (railroad junction), keyboard responses F/J for left/right track, transition symbols indicating whether the order went through or a system error occurred, and verbal good/bad outcome screens.

### Main results and effect sizes

- Participants more often redirected the wagon to the closed track with the colleague (the CBR option; 56%, 95% CI [55%, 57%]) than to the water reservoir (44%, 95% CI [43%, 45%]); these proportions differed from 50%, chi-square(1) = 226.62
- Evidence for model-free learning: a main effect of outcome on stay probability, chi-square(1) = 5.19, OR = 1.08 (participants repeated their choice more often after good than bad outcomes)
- Evidence for model-based learning: a transition type x outcome interaction, chi-square(1) = 7.87, OR = 1.09
- After rare transitions, stay probability did not differ between good (M = 0.886, 95% CI [0.837, 0.921]) and bad (M = 0.887, 95% CI [0.839, 0.922]) outcomes, OR = 0.99, z = -0.13, SE = 0.10
- After common transitions, stay probability was higher after good (M = 0.902, 95% CI [0.861, 0.932]) than bad (M = 0.870, 95% CI [0.818, 0.908]) outcomes, OR = 1.37, z = 4.17, SE = 0.10
- Computational modelling indicated a weak preference for model-free over model-based learning: mean model-based weight w = 45%; 57% of participants had w < .5 and 26% had w < .25, while 43% had w > .5 and only 10% had w > .75
- No self-report scale (Empathic Concern, Emotional Empathy, DCS Deontology, OUS Sacrificial Harm, Cognitive Reflection Test) was associated with the model-based weight w in a single regression model (all VIF < 1.5, all p > .05)
- Pilot (N = 60) confirmed the dilemma was balanced: 45%, 95% CI [32%, 58%] preferred the rule option and 55%, 95% CI [42%, 68%] the CBR option; manipulation checks confirmed 70% and 67% of participants assigned the rule option to a rule-follower and a gut-feeling-follower, and 74% and 71% assigned the CBR option to a consequence-considerer and a reasoner

**Effect sizes:**

- Odds ratios: OR = 1.08 (main effect of outcome, model-free evidence); OR = 1.09 (transition x outcome interaction, model-based evidence); OR = 0.99 (good vs. bad after rare transitions); OR = 1.37 (good vs. bad after common transitions). Model-based weight: mean w = 45% (posterior median per participant; distribution reported as percentages of participants above/below .25, .5 and .75). No Cohen's d, r or R-squared reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own first-stage moral choice and the resulting second-stage state and outcome) [non-social] |
| Source content | outcome (good vs. bad consequence, delivered probabilistically via a Gaussian random walk) [non-social] |
| Target type | self (own decision strategy; and, in the model-based component, the values of the two second-stage states) [non-social] |
| Target content | action/policy (reliance on the rule option vs. the CBR option) and state value [non-social] |

## Algorithmic level

**Winning model:** Hybrid model-based/model-free Q-learning over decision strategies (Daw-style two-step model): Q_total = w x Q_MB + (1 - w) x Q_MF, with Q_MF updated by a delta rule on the moral prediction error (learning rate alpha), Q_MB computed from the fixed 70/30 transition model applied to learned second-stage state values, and softmax choice (inverse temperature tau). Three free parameters: alpha, w, tau. Mean w = 0.45. This was the only model fitted; no alternative models were compared.

**Family:** hybrid model-based and model-free

**Family, as the paper names it (from the paper):** Q-learning with a model-based/model-free mixture weight (Daw et al., 2011 two-step formulation), softmax choice rule

**Class:** Prediction error learning with arbitration between model-based and model-free valuation of moral decision strategies

**MB / MF / Bayesian:** MB/MF hybrid (mixture weight w estimated per participant; mean w = 0.45, so a weak average tilt toward model-free)

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- alpha: learning rate scaling the moral prediction error, applied to Q_MF for strategies and to the second-stage state values V. Prior Uniform[0, 1]. No mean fitted value reported.
- w: mixture weight on the model-based system. Prior Uniform[0, 1]. Mean fitted value = 0.45; 57% of participants below .5, 26% below .25, 43% above .5, 10% above .75.
- tau: inverse softmax temperature over the CBR and rule options. Prior Lognormal(0, 1.4). No mean fitted value reported.
- Initial values of V and Q_MF: prior Normal(0, 1). No mean fitted value reported. No social parameters. Outcome value R was fixed at +1 for a good and -1 for a bad consequence.

**Update rule (LLM generated):**

$$
MPE_t = Q_t^{MF}(CBR) - R_t
$$

**Social term (LLM generated):**

```text
None: no parameter indexes another agent; the social content is in the outcome R_t (a good or bad consequence for a colleague, coded +1/−1) that drives the moral prediction error MPE_t = Q_t^MF(CBR) − R_t (Eq. 1)
```

**Social parameter(s):** None. No parameter indexes a social agent, social information source or other-regarding preference; the model's quantities are the participant's own strategy values, state values and arbitration weight.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Hybrid MB/MF moral two-step model | Q-learning with model-based/model-free mixture weight w and softmax | 3 | none - single model, no formal model comparison; fit assessed by MCMC convergence (R-hat) and by prior predictive and parameter recovery simulations |

**Comparison metric:** None. Only one model was fitted, so no BIC, AIC, LOOIC, exceedance probability or cross-validation is reported. Model adequacy was assessed by prior predictive checks (simulating from the model with different w reproduced the main effect of reward, the transition x reward interaction, or both) and by MCMC convergence diagnostics (two participants removed for R-hat > 1.01). Recovery simulations confirmed that w could be recovered.

**Fitting method:** individual-level-fit (Stan v2.35.00 via cmdstanr v0.8.0.9000; each participant fitted separately with 4 MCMC chains, 20,000 iterations per chain of which 10,000 were warm-up)

**Fitted data:** choice behavior (trial-by-trial first-stage binary choice between the CBR option and the rule option, together with the observed transition type and binary outcome)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A - no neuroimaging

**Key regions:** N/A - no neuroimaging

### Peak coordinates (MNI)

N/A - no neuroimaging data collected

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioural (online, lab.js on Prolific)

**Population:** healthy adults (general population, UK and US Prolific) (not reported as a range; mean age 37.23, SD 11.96)

**Sample size:** N = 130 analyzed (150 recruited from UK and US Prolific samples; 8 excluded for incompletely recorded responses due to a technical issue, 8 for failing the second comprehension-check attempt, 4 for failing two or more attention checks). Mean age 37.23 (SD 11.96); 63 female, 67 male. A further 2 participants were removed from the modelling analysis for R-hat > 1.01. Separate pilot N = 60 for option balancing.

**Publication type:** peer-reviewed conference proceedings (Proceedings of the 47th Annual Conference of the Cognitive Science Society, 2025; CC BY)

**Preregistered:** Yes - experiment and data analysis preregistered on AsPredicted (#185758); materials stated to be on OSF, no link given in the paper

**Code / repository:** not reported

**Limitations (from the paper):**

- One alternative explanation for our findings could be that rather than learning about decision mechanisms, people learned about specific behaviours (e.g., whether to press F or J
- whether to direct a wagon toward a colleague or a water reservoir) ... this interpretation cannot be entirely ruled out with the data collected in the current version of the moral dilemma two-step task
- It is often difficult to relate questionnaire measures to responses in behavioural tasks, likely because the reliability of tasks can be low when they are used to measure individual differences ... In the current study, we calibrated the statistical power to be able to detect model-based and model-free learning in the choice data rather than for relating evidence for either learning type to questionnaire measures. Given the low reliability of tasks as individual difference measures, the study likely had much lower power for the latter purpose
- our computational modeling approach made a simplifying assumption by using only two reward values for outcomes (one for positive and one for negative outcomes). Future work should measure how participants experience the outcomes and use this information to model the prediction error more accurately

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- wc_rule2 (MEDIUM): scored Partial rather than No because the competing model-based and model-free hypotheses are represented as nested extremes of the single hybrid model (w = 1 vs. w = 0) and are tested behaviourally via the transition x outcome design, but no distinct models were fitted and compared. The contract's hard rule (1 model -> rule2 = No or Partial) is satisfied.
- wc_rule3 (MEDIUM): prior predictive checks are described as simulating from the model with different w before fitting, which meets the rule; scored Yes.
- wc_rule5 (MEDIUM): recovery was demonstrated for the mixture weight w only ('This model recovered the weights well'), not for alpha or tau, hence Partial.
- model_params (MEDIUM): only the mean and coarse bins of w are reported; no fitted values for alpha or tau.
- effect_size (MEDIUM): only odds ratios are available; the two key ORs (1.08, 1.09) are very close to 1.
- doi (HIGH): the proceedings paper carries no DOI; the eScholarship permalink is recorded instead.
- ecological_validity (MEDIUM): inferred from the design rather than stated by the authors.

---

Study ID `0233244650bf4d58e_s1` · [Open this study on the review website](../index.html#paper/tahmasebi2025a)
