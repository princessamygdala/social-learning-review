# Hawthorne-Madell et al. (2019), Study 4 of 4

**Reasoning about social sources to learn from actions and outcomes**

Hawthorne-Madell, D., & Goodman, N. D. (2019). Reasoning about social sources to learn from actions and outcomes. Decision, 6(1), 17-60. https://doi.org/10.1037/dec0000088

2019 · peer-reviewed journal · [DOI: 10.1037/dec0000088](https://doi.org/10.1037/dec0000088)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](hawthornemadell2019a.md) · [Study 2](hawthornemadell2019b.md) · [Study 3](hawthornemadell2019c.md) · Study 4

Tags: online, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether learners infer a social source's reliability from the consistency between his observed evidence and his bet, and whether this inferred reliability transfers to how much his bet influences them on a subsequent trial.

**Study focus (LLM generated):** Trait inference and its transfer: whether learners infer a social source's reliability from the consistency between his observed evidence and his chosen action, and then carry that inferred trait forward to determine how much they learn from his next, uninformative-about-reliability bet. This is the only experiment in the paper in which a belief about the source is updated by evidence and applied on a later trial.

**Task description:** In a first 'complete information' trial participants saw the fictional previous participant's unobscured results table (he had seen horse x win 8 of 10) alongside his bet, which was either consistent with that record or, for the other between-participants group, against it. A second 'transfer' trial then followed the standard Experiment 1 format (participant sees horse x win 1 of 5; the source, who saw 10 races, bets on horse x), after which participants rated horse x's chances and judged the source's reliability.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Joint: other (whether Zach's bet was consistent with his own visible 10-race record) and world (own table of five observed race outcomes on the transfer trial) |
| Target (learns about) | Primarily other (Zach's reliability as a stable trait), then world (horse x's latent skill on the transfer trial, weighted by that inferred trait) |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | none free (measured: p(s_l) prior, α values; prior p(α) = .77 taken from Experiments 1-2) |
| Y, fit to | self-report ratings: group-level mean four-point reliability judgments (converted to a probability that the actor is reliable) and group-level mean estimates of horse x's chance of winning on a 0-100 continuum |

## Computational level

**Players:** Single agent (participant), dyadic-observational (one fictional social source, 'Zach', who is described as a previous participant but never actually interacts)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Source credibility and expertise; Social cue integration; Competence and reliability as attributes

**Agent goal:**

- Prediction: Predicting horse x's chance of winning on the transfer trial (own 1/5 record plus Zach's bet after seeing 10 races), weighted by the inferred reliability of Zach.
- Inference: Inferring Zach's reliability (rationality parameter alpha) from whether his bet was consistent with his visible 8/10 record, and inferring his unseen observations on the transfer trial.

**Partner type:** artificial (The same fictional scripted previous participant 'Zach', whose full results table and bet were shown on the complete-information trial; no interaction.)

**Setting:** online

**Stimuli:** Tables of head-to-head race results between two randomly named fictional horses, including the source's own unobscured 10-race results table on the complete-information trial and his obscured table on the transfer trial; a speech bubble stating his bet and the number of races he saw; a 0-100 'certainly will / certainly won't' response continuum; a four-point 'very unreliable' to 'very reliable' debriefing scale

### Main results and effect sizes

- The consistency manipulation shifted reliability attributions as predicted: 88% of participants called the source reliable when his bet matched his visible record versus 33% when it contradicted it (chi-square(1) = 23); the model made the same inference (simulated .80 vs .17; MSE = 1.6e-3)
- The manipulation carried over to the next trial: when the source had previously bet consistently he was subsequently more influential (t(78) = 2.1; mean estimate of horse x's chances .38 +/- .034 vs .30 +/- .023; model simulation .37 vs .26; MSE = 3.8e-2)
- The transfer effect was fully mediated by the induced reliability attribution: entering both condition and reliability attribution, reliability was significant (beta = 0.14, t(77) = 3.0) while the condition effect vanished (beta = 0.009, t(77) = 0.20); Sobel z = 2.6
- Participants listened to the source 2.9 times more in the consistent than the inconsistent condition
- In the cross-experiment model comparison, the fixed-reliability model M4 (which never updates) fails on this experiment while the always-updating model M6 fails on Experiments 1 and 2; only the flexibly updating models M5 and M7 account for both patterns (M7 average fit across figures = .95)

**Effect sizes:**

- Model-vs-data fits: MSE = 1.6e-3 for the reliability attribution (data .88 +/- .052 and .33 +/- .074 vs. simulation .80 and .17); MSE = 3.8e-2 for the transfer trial (data .38 +/- .034 and .30 +/- .023 vs. simulation .37 and .26). Regression betas: 0.14 (reliability attribution in the mediation model) and 0.009 (condition, once the mediator is entered). Ratio-of-influence: 2.9x. All other results are reported as test statistics only (chi-square(1) = 23, t(78) = 2.1, t(77) = 3.0, t(77) = 0.20, Sobel z = 2.6). No Cohen's d, r, eta-squared, R-squared for this experiment's regressions, BF or odds ratios are reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (Zach, a fictional 'previous participant') -- on the complete-information trial his own results table is visible alongside his bet. Also **joint** with non-social: source type (non-social): world (the learner's own table of five observed race results, used on the transfer trial). [social] |
| Source content | action/policy (Zach's bet) evaluated against his visible evidence -- the diagnostic quantity is the consistency between the two. Source content (non-social): outcome (race results in both his visible table and the learner's own). [social] |
| Target type | other (Zach's reliability, i.e. the noise in his decision rule) -- the primary target on the complete-information trial. Target type (non-social): world (horse x's latent skill) -- the queried judgment on the transfer trial. [social] |
| Target content | state (trait; Zach's stable reliability/decision noise, assumed constant across his bets). Target content (non-social): state (world state; horse x's latent skill). [social] |

## Algorithmic level

**Winning model:** Integrative learner with inferred reliability, zero free parameters: on the complete-information trial the learner inverts p(alpha | b_z, k_z, n_z) proportional to p(b_z | k_z, n_z, alpha) * p(alpha) with prior p(alpha) = .77 (the average measured proportion from Experiments 1 and 2); the resulting posterior over alpha is then carried into the standard integrative learner p(s_l | b_z, n_z, k_l, n_l, alpha) proportional to p(b_z | s_l, n_z, alpha) * p(k_l | s_l, n_l) * p(s_l) on the transfer trial. In the cross-experiment comparison this corresponds to the flexibly-updating models M5/M7 (average fit .93 and .95) rather than to the never-updating M4 (.79) or always-updating M6 (.64).

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian generative-model inference (nested/hierarchical Bayesian inversion; binomial observation likelihood with a softmax action likelihood, with the softmax inverse-temperature itself inferred), implemented in Church with exact inference

**Class:** Trait inference from action-evidence consistency, and its use as a weighting term in subsequent evidence integration (inverse planning applied to recover the actor's decision noise rather than his beliefs)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- The same parameters as Experiment 1 with one change: instead of fixing the probability that the actor is reliable to a measured proportion, the model was allowed to infer his reliability from his behavior on the complete-information trial (Equation 16), with the PRIOR probability of his being reliable set to .77, the average measured proportion from Experiments 1 and 2 [S]. Retained unchanged: the empirically derived horse-skill prior p(s_l); alpha = infinity for a reasonable actor and alpha = 0 for an unreasonable one [S]. Confidence parameters do not apply here because the actor states no confidence. Zero free parameters, although the authors note that 'the choice of which of the four experimental situations led to reliability updates could be seen as a single free parameter'.

**Update rule (LLM generated):**

$$
p(\alpha  | b_z, k_z, n_z) \propto  p(b_z | k_z, n_z, \alpha ) p(\alpha )
$$

**Social term (LLM generated):**

$$
p(b_z | k_z, n_z, \alpha ) = \int _{s_z} p(b_z | s_z, \alpha ) p(s_z | n_z, k_z) ds_z
$$

**Social parameter(s):** alpha [S] -- the actor's reliability, here treated as a latent variable INFERRED by the learner from the consistency between his visible evidence and his bet, rather than fixed; p(alpha) = .77 [S] -- the prior probability of reliability, carried over from the measured proportions in Experiments 1 and 2. The inferred posterior over alpha is the quantity that mediates the transfer effect.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 direct learner | Bayesian belief updating from own observations only | 1 | R-squared vs. group means; 0 on the reliability-update data (Table 5 rightmost data column); average across figures = .22 |
| M2 pure-social learner | Bayesian inverse planning from the actor's bet only | 7 | R-squared; average = .46 |
| M3 integrative learner, no reliability attribution | Bayesian integrative inference, fixed decision noise | 1 | R-squared = 0 on the reliability-update data; average = .59 |
| M4 fixed-reliability integrative learner (never updates) | Bayesian integrative inference | 0 | R-squared = 0 on the reliability-update data; average = .79 |
| M5 flexibly-update-reliability integrative learner | Bayesian integrative inference | 0 | R-squared = .98 on the reliability-update data; average = .93 |
| M6 always-update-reliability integrative learner (ideal Bayesian) | Bayesian integrative inference | 0 | R-squared = .98 on the reliability-update data but .73/.17/.74/.17 on Experiment 1 and 2 panels; average = .64 |
| M7 fully specified integrative learner | Bayesian integrative inference with nested theory of mind, reliability and confidence attribution | 0 | R-squared = .98 on the reliability-update data; average = .95 |

**Comparison metric:** R-squared (and MSE) of predicted vs. observed group means (Table 5); for this experiment the reported quantities are MSE = 1.6e-3 for the reliability attribution and MSE = 3.8e-2 for the transfer trial, and the cross-experiment average fit column that separates M4 (.79), M5 (.93), M6 (.64) and M7 (.95). No BIC, AIC, LOOIC, exceedance probability, cross-validation or LRT.

**Fitting method:** params-calculated-independently, then simulate-and-compare at the group level. Parameters were carried over from Experiments 1 and 2, with the reliability prior set to their average measured proportion; the model then inferred the actor's reliability from the manipulation exactly as participants did, and its simulated group means were compared with the observed condition means (Tables 3 and 4). No individual-level fitting and no likelihood-based estimation.

**Fitted data:** self-report ratings: group-level mean four-point reliability judgments (converted to a probability that the actor is reliable) and group-level mean estimates of horse x's chance of winning on a 0-100 continuum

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

**Population:** Healthy adults, general online population (Amazon Mechanical Turk) (Mean age 31 years; exact range not reported)

**Sample size:** N=80 (mean age 31 years, 51% female), 40 randomly assigned to each of the consistent and inconsistent conditions; recruited on Amazon Mechanical Turk, 4-7 min, small payment. Exact age range not reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The current evidence cannot determine which explanation best accounts for the differential reasoning about reliability across our experiments, and future investigations are therefore necessary to determine the cause of this pattern of reasoning and interrelated questions like whether the effect of the strength and salience of evidence is graded or whether there is a threshold at which participants will begin to reason about (rather than just using) reliability and other traits
- the general conception of reliability is likely richer than was exposed in our experimental set-up, for instance gradation in reliability was limited by the four-point scale we used to assess it, and we then further binned responses into two categories
- our model treated reliability as simply the noise of a person's decision rule, and it is likely that people also consider other ways in which actors could be (un)reliable, such as the way they form beliefs, and we were unable to distinguish between these two sources of (un)reliability from the limited evidence that people received in our experiments
- the model itself does not specify what circumstances will lead learners to update their estimate of adviser attributes, we make the auxiliary hypothesis that this happens in our setting only when explicit and strong evidence is available, which is clearly an important direction for future work
- though the choice of which of the four experimental situations led to reliability updates could be seen as a single free parameter
- across the four experiments the participants' knowledgeability from direct evidence was held constant
- our experimental scenario provided a simple domain where the situation makes the nature of the actor's attributes transparent, and exploring more complicated situations may expose additional complexity of people's naturalistic social reasoning.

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

- how_model_fit (HIGH confidence in the description, flagged because it does not map onto the schema's categories); wc_rule4 (MEDIUM -- no MLE or Bayesian fitting; parameters carried over from independent elicitations, hence 'Partial'); wc_rule10 (MEDIUM -- code freely available at probmods.org/v1/lfz.html, no data availability statement); eligibility_flag (MEDIUM -- this is the boundary case for 'learning over time' and a second reader should confirm the ruling); model_params zero-free-parameter claim (MEDIUM -- the authors themselves note the updating rule could count as one free parameter); the Table 5 column labelled 'Tables 2 and 3' (MEDIUM -- the text describes the reliability-update results in Tables 3 and 4, so the Table 5 note appears mislabelled; the per-model values quoted for this experiment are read from that column).

---

Study ID `75e9a8aefbec06087_s4` · [Open this study on the review website](../index.html#paper/hawthornemadell2019d)
