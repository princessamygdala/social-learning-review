# Hawthorne-Madell et al. (2019), Study 1 of 4

**Reasoning about social sources to learn from actions and outcomes**

Hawthorne-Madell, D., & Goodman, N. D. (2019). Reasoning about social sources to learn from actions and outcomes. Decision, 6(1), 17-60. https://doi.org/10.1037/dec0000088

2019 · peer-reviewed journal · [DOI: 10.1037/dec0000088](https://doi.org/10.1037/dec0000088)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](hawthornemadell2019b.md) · [Study 3](hawthornemadell2019c.md) · [Study 4](hawthornemadell2019d.md)

Tags: online, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How does a learner integrate a social source's bet with her own direct evidence as a function of the source's knowledgeability (number of races he saw) and his perceived reliability, as predicted by the integrative learner model?

**Study focus (LLM generated):** Learning from advice / learning from another person's goal-directed action: how a learner infers what a social source knows from the bet he places, and integrates that social evidence with her own directly observed evidence about the same world state. Experiment 1 manipulates the source's knowledgeability (how many races he saw, 0/5/10/20/30, between participants) and measures the learner's spontaneous attribution of his reliability, testing whether knowledgeability and reliability interact and whether the learner's estimate of what the source saw mediates the effect of his knowledgeability.

**Task description:** Participants watched a series of head-to-head races between two fictional horses and then, on each test trial, saw a summary table of five races involving a new pair of horses, were told how many races a fictional previous participant ('Zach') had independently seen of that same rivalry, and were told which horse Zach bet on. They then filled in their guess of what Zach's own (hidden) results table looked like and rated the chance that the queried horse would win the next race on a 0-100 continuum.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Joint: other (Zach's binary bet and his stated number of observations) and world (own table of five observed race outcomes) |
| Target (learns about) | Primarily world (horse x's latent skill / chance of winning the next race); secondarily other (Zach's unobserved evidence and his reliability) |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | none free (all seven quantities measured from independent data: p(s_l) prior, alpha_reasonable = infinity, alpha_unreasonable = 0, p(α) = .74, two confidence thresholds, p(σ)) |
| Y, fit to | self-report ratings (group-level mean estimates of horse x's chance of winning on a 0-100 continuum); also participants' free-typed estimates of the actor's hidden results table and their four-point debriefing reliability rating, both used as measured model inputs rather than as fitting targets |

## Computational level

**Players:** Single agent (participant), dyadic-observational (one fictional social source, 'Zach', who is described as a previous participant but never actually interacts)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Source credibility and expertise; Social cue integration; Belief and knowledge inference

**Agent goal:**

- Prediction: Predicting the chance that horse x wins the next race (0-100) from the participant's own five observed races combined with Zach's bet.
- Inference: Inferring what Zach's hidden results table looked like (his observations) and whether he bets reliably, given how many races he saw and which horse he bet on.

**Partner type:** artificial (A fictional 'previous participant' given a random male name (Zach) whose bets and stated number of observed races were scripted by the experimenters; no interaction.)

**Setting:** online

**Stimuli:** Tables of head-to-head race results between two randomly named fictional horses; an animation of the races; a speech bubble in which Zach states which horse he bet on and how many races he saw; an obscured results table for Zach with clickable question marks; a 0-100 'certainly will / certainly won't' response continuum

### Main results and effect sizes

- When Zach had seen no races participants ignored him: their estimates were indistinguishable from the non-social baseline trials (beta = 6.7e-4, t = 0.026, n.s.), whereas when he had seen races their estimates moved toward his bet (beta = 0.13, t = 5.0)
- The more races Zach had seen, the more participants' estimates moved toward his bet (beta = 4.9e-3, chi-square(1) = 19; Table 2 reports chi-square(1) = 16 for this same prediction)
- Participants' own observed record of horse x predicted their estimate (beta = 0.42, chi-square(1) = 7.5)
- 74% of participants judged Zach reliable at debriefing; those who did gave estimates more consistent with his bet than the 26% who did not (beta = 0.12, chi-square(1) = 25; Table 2 reports chi-square(1) = 22). The proportion judging him reliable did not depend on how many races he saw (chi-square(3) = 1.2, n.s.)
- Knowledgeability x reliability interaction (beta = 5.0e-3, chi-square(1) = 4.6): the effect of races seen held only for participants who judged Zach reasonable (beta = 6.4e-3, chi-square(1) = 21) and was absent for those who did not (beta = 1.5e-3, chi-square(1) = 0.84)
- Participants' estimate of what Zach had seen predicted their own estimate (beta = 9.8e-2, chi-square(1) = 7.5) and fully mediated the effect of his knowledgeability (Sobel z = 3.5; with the mediator included the knowledgeability effect fell to beta = 1e-3, t(477) = 0.20, while the mediator remained beta = 7e-3, t(477) = 3.5)
- The zero-free-parameter integrative learner model tracked the group means across the full knowledgeability manipulation (R-squared = .96, MSE = 6.3e-4) and across the reliability x knowledgeability interaction (R-squared = .88, MSE = 2.5e-3)
- Zach's overall influence was modest even when he had seen six times as many races as the participant, and participants' explicit intuitions were poorly calibrated: 34 separate MTurk respondents said Zach would need to have seen 12.3 races on average before they would be persuaded when they had seen horse x lose all five of theirs
- In the maximally Zach-consistent trials his bet paradoxically lowered participants' estimate of horse x relative to baseline; this effect is followed up in Experiment 3

**Effect sizes:**

- Model-vs-group-mean fits: R-squared = .96 (MSE = 6.3e-4) for the knowledgeability manipulation; R-squared = .88 (MSE = 2.5e-3) for the reliability x knowledgeability panel. Mixed-effects betas (dependent variable on a 0-1 scale): 0.13 (knowledgeable vs. not), 0.42 (own observed record), 0.12 (perceived reliability), 9.8e-2 (estimate of Zach's observations), 4.9e-3 (number of races Zach saw), 5.0e-3 (knowledgeability x reliability interaction), 6.4e-3 / 1.5e-3 (reasonable / unreasonable subgroups), 6.7e-4 (Zach saw zero races vs. baseline). No Cohen's d, r, eta-squared, R-squared for individual-level regressions, BF or odds ratios are reported; all other inferential results are given as chi-square, t or Sobel z statistics only.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (Zach, a fictional 'previous participant'). Source type (non-social): world (a table of previously observed head-to-head race results). [social] |
| Source content | action/policy (which horse Zach bet on) plus the stated number of races he had seen, which specifies his knowledgeability. Source content (non-social): outcome (which horse won in each of the learner's own five observed races). [social] |
| Target type | world (horse x's underlying skill, i.e. its probability of winning the next race) -- this is the queried judgment. Target type (social): other (Zach) -- participants also reported what they thought Zach had observed and, at debriefing, how reliable he was. [non-social] |
| Target content | state (world state; horse x's latent skill parameter s_l). Target content (social): state (mental state; Zach's unobserved evidence and resulting beliefs) and trait (his reliability/decision noise). [non-social] |

## Algorithmic level

**Winning model:** Integrative learner (M7 family), zero free parameters: p(s_l | b_z, n_z, k_l, n_l, alpha) proportional to p(b_z | s_l, n_z, alpha) * p(k_l | s_l, n_l) * p(s_l), with an inner theory-of-mind model of the actor p(b_z = x | s_z, alpha) proportional to exp(alpha * s_z) and p(s_z | n_z, k_z) proportional to binomial(s_z, n_z) * p(s_z); the learner is a mixture over a reasonable actor (alpha = infinity) with probability p(alpha) = .74 and an unreasonable actor (alpha = 0) with probability .26

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian generative-model inference (nested/hierarchical Bayesian inversion; binomial observation likelihood with a softmax action likelihood), implemented in the probabilistic programming language Church with exact inference

**Class:** Inverse planning and trait inference: recovering an actor's latent evidence and reliability from his choice, then integrating that recovered social evidence with direct evidence about the same latent world variable (cue integration)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Seven parameters, all measured from independent data, zero free: (1) p(s_l), the empirical prior over horse x's skill, discretized to 10 evenly spaced points on [0,1] and estimated from participants' own non-social baseline trials by bootstrapping the mean (1,000 samples) and minimizing mean absolute error, constrained symmetric about .5; (2) alpha_reasonable = infinity (strict expected-utility maximization) [S]; (3) alpha_unreasonable = 0 (random betting) [S]; (4) p(alpha) = .74, the measured proportion of Experiment 1 participants who judged Zach reliable at debriefing [S]; (5)-(6) confidence utterance thresholds, median 51% (moderate) and 73% (high), measured in a separate 40-participant elicitation [S] (not used in Experiment 1, where Zach states no confidence); (7) p(sigma) = .53, the measured proportion spontaneously attributing high confidence [S] (used for the fully specified model applied to Experiment 1 in the Experiment 3 section). Parameters (2) and (3) were measured in a separate 40-participant elicitation in which all 20 participants told Zach was 'reasonable' said he would bet on horse x as soon as it won a majority of his races, and participants told he was 'unreasonable' said he would bet on x exactly half the time (logistic regression, no effect of horse x's record, chi-square(1) = 0.82, n.s.).

**Update rule (LLM generated):**

$$
p(s_l | b_z, n_z, k_l, n_l, \alpha ) \propto  p(b_z, k_l | s_l, n_l, n_z, \alpha ) p(s_l)
$$

**Social term (LLM generated):**

$$
p(b_z | k_z, n_z, \alpha ) = \int _{s_z} p(b_z | s_z, \alpha ) p(s_z | n_z, k_z) ds_z
$$

**Social parameter(s):** alpha [S] -- the actor's 'rationality'/reliability parameter, the inverse decision-noise of his softmax betting rule; simplified to two levels, alpha = infinity ('reasonable') and alpha = 0 ('unreasonable'). p(alpha) [S] -- the proportion of learners who a priori treat the actor as reasonable, measured as .74 in this experiment. n_z, the actor's knowledgeability (number of races observed), is an experimentally manipulated quantity in the model rather than a fitted parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 direct learner | Bayesian belief updating from own observations only (binomial likelihood, empirical skill prior) | 1 | R-squared of predictions vs. group means; average fit across figures = .22 |
| M2 pure-social learner | Bayesian inverse planning from the actor's bet only | 7 | R-squared; average fit = .46 |
| M3 integrative learner, no reliability attribution (fixed decision noise, free parameter) | Bayesian integrative inference | 1 | R-squared; average fit = .59 (the only model in the set with a free parameter) |
| M4 integrative learner, reliability attributed but never updated | Bayesian integrative inference with a mixture over actor rationality | 0 | R-squared; average fit = .79 |
| M5 integrative learner, reliability attributed and flexibly updated (no confidence attribution) | Bayesian integrative inference | 0 | R-squared; average fit = .93 |
| M6 integrative learner, reliability always updated (ideal Bayesian) | Bayesian integrative inference | 0 | R-squared; average fit = .64 |
| M7 fully specified integrative learner (reliability attributed and flexibly updated, confidence attributed) | Bayesian integrative inference with nested theory of mind | 0 | R-squared; average fit = .95 (Table 5); the text also quotes an overall fit of R-squared = .96 |

**Comparison metric:** R-squared (and mean squared error) of the model's predicted group means against participants' observed group means, computed per summary figure and averaged across figures (Table 5). No BIC, AIC, LOOIC, exceedance probability, cross-validation accuracy or likelihood-ratio test is reported, because the models are not fitted to the data they predict.

**Fitting method:** params-calculated-independently, then simulate-and-compare at the group level. Every parameter was measured in a separate elicitation experiment or from participants' own non-social baseline trials, and the resulting fully specified model generated predictions that were compared with condition-level mean responses. No individual-participant parameter estimation, no likelihood-based (MLE or Bayesian) fitting to the target data, and no per-subject model comparison. The horse-skill prior was chosen by minimizing mean absolute error between the direct-learner model and bootstrapped baseline group means, which is an optimization against group aggregates rather than a likelihood fit.

**Fitted data:** self-report ratings (group-level mean estimates of horse x's chance of winning on a 0-100 continuum); also participants' free-typed estimates of the actor's hidden results table and their four-point debriefing reliability rating, both used as measured model inputs rather than as fitting targets

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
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

**Field of study:** Cognitive science

**Method:** behavioural (online; Amazon Mechanical Turk)

**Population:** Healthy adults, general online population (Amazon Mechanical Turk) (Mean age 29 years; exact range not reported)

**Sample size:** N=200 (mean age 29 years, 57% female), 40 randomly assigned to each of five between-participant knowledgeability conditions (Zach saw 0, 5, 10, 20 or 30 races); recruited on Amazon Mechanical Turk, 6-9 min, small payment. Exact age range not reported. Auxiliary samples reported in this section but not part of the main N: 40 participants for the alpha elicitation, 30 participants for a control version omitting the 'what did Zach see' question, and 34 free-response respondents for the intuition probe.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Our experimental scenario provided a simple domain for measuring social information integration where the situation makes the nature of the actor's attributes transparent, for example, knowledge is simply the number of races observed
- exploring more complicated situations where these assumptions no longer hold may expose additional complexity of people's naturalistic social reasoning
- across the four experiments the participants' knowledgeability from direct evidence, that is, the number of races they observed, was held constant
- the general conception of reliability is likely richer than was exposed in our experimental set-up, for instance, gradation in reliability was limited by the four-point scale we used to assess it, and we then further binned responses into two categories
- our model treated reliability as simply the noise of a person's decision rule, and it is likely that people also consider other ways in which actors could be (un)reliable, such as the way they form beliefs
- the current evidence cannot determine which explanation best accounts for the differential reasoning about reliability across our experiments
- the learner's understanding of the actor's knowledge and prior beliefs was constrained in our experiments, which allowed us to adopt a simple model of knowledge that will not necessarily hold in general (we assumed learners thought the actor shared their prior distribution over horse skill, and assumed common knowledge of the causal structure of the domain)
- in our experiments we restricted the 'communication' to an actor's goal-directed action, whereas actors are often learner-oriented, interacting with the learner with communicative, pedagogical, or nefarious intent
- the developmental trajectory of the integration of social information with other evidence remains open
- we haven't addressed the quantitative dynamics of integrating information from multiple actors
- our model simply indicates whether learners combine information rationally given their beliefs about the situation, which points to an important limitation of the narrowly defined Bayesian learner we present.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- how_model_fit (HIGH confidence in the description itself, but flagged because it does not map cleanly onto the schema's categories: it is params-calculated-independently plus simulate-and-compare at group level, never individual-level-fit); wc_rule4 (MEDIUM -- no MLE or Bayesian fitting is reported anywhere; parameters were measured in independent elicitation experiments and the horse-skill prior was set by minimizing mean absolute error to bootstrapped group means, so 'Partial' reflects a principled but non-likelihood-based determination of parameters rather than silence); wc_rule10 (MEDIUM -- model code is explicitly stated to be freely available and executable at probmods.org/v1/lfz.html, but there is no data availability statement and no repository for the behavioral data); model_class (MEDIUM -- the authors call it an 'integrative learner' with a nested theory of mind; 'inverse planning' is our categorization, supported by the paper's own alignment with Baker et al. 2009 action-understanding-as-inverse-planning); eligibility_flag (HIGH confidence in the reasoning, but the learning-over-time judgment is a boundary call that a second reader should confirm); effect_size (HIGH -- values are as printed, but note the text/Table 2 discrepancies recorded in concerns).

---

Study ID `75e9a8aefbec06087_s1` · [Open this study on the review website](../index.html#paper/hawthornemadell2019a)
