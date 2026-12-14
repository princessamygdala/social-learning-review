# Hawthorne-Madell et al. (2019), Study 2 of 4

**Reasoning about social sources to learn from actions and outcomes**

Hawthorne-Madell, D., & Goodman, N. D. (2019). Reasoning about social sources to learn from actions and outcomes. Decision, 6(1), 17-60. https://doi.org/10.1037/dec0000088

2019 · peer-reviewed journal · [DOI: 10.1037/dec0000088](https://doi.org/10.1037/dec0000088)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](hawthornemadell2019a.md) · Study 2 · [Study 3](hawthornemadell2019c.md) · [Study 4](hawthornemadell2019d.md)

Tags: online, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How does a social source's explicitly stated confidence in his bet change how much his bet shifts the learner's belief about the horse, and how does this interact with his perceived reliability?

**Study focus (LLM generated):** Learning from advice: the effect of a social source's explicitly stated confidence on how much his action shifts the learner's belief about a world state, and whether that effect depends on the learner's spontaneous attribution of the source's reliability. Confidence (high vs. low on the trials where his bet conflicted with the learner's own evidence) was manipulated between participants, with the source's knowledgeability held constant at 10 races.

**Task description:** Procedures were identical to Experiment 1 except that the fictional previous participant, who always reported having seen 10 races, additionally stated his confidence in his bet ('I bet on horse x with [high/low] confidence'). On the trials where his bet conflicted with the participant's own five observed races he expressed high confidence for one between-participants group and low confidence for the other; participants again estimated what he had seen and rated horse x's chance of winning the next race.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Joint: other (Zach's bet plus his stated confidence, with knowledgeability fixed at 10 races) and world (own table of five observed race outcomes) |
| Target (learns about) | Primarily world (horse x's latent skill); secondarily other (Zach's unobserved evidence and his reliability) |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | none free (measured: p(s_l) prior, alpha_reasonable = infinity, alpha_unreasonable = 0, p(α) = .83, confidence thresholds 51% and 73%) |
| Y, fit to | self-report ratings (group-level mean estimates of horse x's chance of winning on a 0-100 continuum); participants' estimates of Zach's hidden results table and their debriefing reliability rating served as measured model inputs |

## Computational level

**Players:** Single agent (participant), dyadic-observational (one fictional social source, 'Zach', who is described as a previous participant but never actually interacts)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Mentalizing and social inference; Source credibility and expertise; Social cue integration; Confidence and information weighting; Belief and knowledge inference

**Agent goal:**

- Prediction: Predicting horse x's chance of winning the next race from own observations plus Zach's bet and stated confidence.
- Inference: Inferring what Zach saw (his results table) and his reliability from his bet and his stated high or low confidence.

**Partner type:** artificial (The same fictional scripted previous participant 'Zach', now also stating high or low confidence in his bet; no interaction.)

**Setting:** online

**Stimuli:** Tables of head-to-head race results between two randomly named fictional horses; a speech bubble in which Zach states which horse he bet on, that he saw 10 races, and his high or low confidence; an obscured results table for Zach; a 0-100 'certainly will / certainly won't' response continuum

### Main results and effect sizes

- Zach's stated confidence significantly affected participants' estimates of horse x's chances (beta = 0.13, chi-square(1) = 11), and the zero-free-parameter integrative learner model captured this (R-squared = .99, MSE = 1.6e-3)
- A high-confidence bet was 2.6 times as influential as a low-confidence bet, relative to the non-social baseline; compared with the matched Experiment 1 condition in which Zach saw 10 races and stated no confidence, his high-confidence bet was 2.1 times as influential and his low-confidence bet 0.9 times as influential
- Confidence mattered more than knowledgeability: the model predicted, and the Experiment 1 vs. Experiment 2 comparison confirms, that an actor who saw 10 races and expressed confidence is more influential than one who saw three times as many races but expressed none. This rules out a general discounting of social information as the explanation for the modest effect in Experiment 1
- Participants remained sensitive to their own evidence (beta = 0.37, chi-square(1) = 34), to their judgment of Zach's reliability (beta = 0.15, chi-square(1) = 8.7), and to their estimate of the proportion of x wins Zach had seen (beta = 0.17, chi-square(1) = 4.7)
- Reliability moderated the confidence effect (interaction beta = 0.15, chi-square(1) = 4.0; model R-squared = .99, MSE = 1.6e-3): among participants who judged Zach reasonable his confidence mattered (beta = 0.15, chi-square(1) = 12), while among those who did not it had no effect (beta = 8.7e-3, chi-square(1) = 1.5e-2)
- The proportion of participants judging Zach reliable (83%) did not differ between the high- and low-confidence conditions (chi-square(1) = 0, n.s.), so the confidence effect was not driven by a change in perceived reliability
- Model fit to the confidence-by-own-evidence panel: R-squared = .99, MSE = 8.1e-4

**Effect sizes:**

- Model-vs-group-mean fits: R-squared = .99 (MSE = 1.6e-3) for the confidence effect and for the confidence x reliability panel; R-squared = .99 (MSE = 8.1e-4) for the confidence-by-own-evidence panel. Mixed-effects betas: 0.13 (confidence), 0.37 (own observed record), 0.15 (perceived reliability), 0.17 (estimate of Zach's observations), 0.15 (reliability x confidence interaction), 0.15 / 8.7e-3 (reasonable / unreasonable subgroups). Ratio-of-influence measures: 2.6x (high vs. low confidence), 2.1x and 0.9x (vs. the unspecified-confidence condition of Experiment 1). No Cohen's d, r, eta-squared, BF or odds ratios reported; other results are given as chi-square statistics only.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (Zach, a fictional 'previous participant'). Source type (non-social): world (a table of previously observed head-to-head race results). [social] |
| Source content | action/policy (which horse Zach bet on) plus state (mental state; his stated high or low confidence, i.e. his metacognitive belief about whether his bet will succeed). Source content (non-social): outcome (which horse won in each of the learner's own five observed races). [social] |
| Target type | world (horse x's latent skill). Target type (social): other (Zach's unobserved evidence and his reliability). [non-social] |
| Target content | state (world state; horse x's latent skill parameter s_l). Target content (social): state (mental state; the hidden race record that would make Zach bet as he did with the confidence he expressed) and trait (his reliability). [non-social] |

## Algorithmic level

**Winning model:** Integrative learner extended with confidence (M7 family), zero free parameters: p(s_l | sigma, b_z, n_z, k_l, n_l, alpha) proportional to p(sigma | b_z, s_l, n_z, alpha) * p(b_z | s_l, n_z, alpha) * p(k_l | s_l, n_l) * p(s_l), where the confidence signal sigma is emitted when the actor's metacognitive belief c_z = p(b_z | s_l, n_z, alpha) falls in the interval [c_min(sigma), c_max(sigma)], with empirically measured thresholds of 51% (moderate) and 73% (high); p(alpha) = .83 in this experiment

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian generative-model inference (nested/hierarchical Bayesian inversion; binomial observation likelihood, softmax action likelihood, threshold-semantics likelihood for the confidence utterance), implemented in Church with exact inference

**Class:** Inverse planning and trait inference: recovering an actor's latent evidence, metacognitive state and reliability from his choice and his confidence report, then integrating that recovered social evidence with direct evidence about the same latent world variable

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- The same seven measured parameters as Experiment 1, zero free, with two differences: p(alpha) [S] was set to .83, the proportion of Experiment 2 participants who judged Zach reliable at debriefing; and the confidence utterance thresholds [S] now enter the model, measured in a separate 40-participant elicitation in which a fictional prior 'Zach' stated high, moderate or low confidence and participants gave the lower and upper bounds of his implied belief that his bet was correct, yielding median cutoffs of 51% (moderate) and 73% (high). The horse-skill prior p(s_l) and the alpha values (infinity when reasonable, 0 when unreasonable) [S] are reused unchanged from Experiment 1.

**Update rule (LLM generated):**

$$
p(s_l | \sigma , b_z, n_z, k_l, n_l, \alpha ) \propto  p(\sigma , b_z, k_l | s_l, n_l, n_z, \alpha ) p(s_l)
$$

**Social term (LLM generated):**

$$
p(\sigma  | b_z, s_l, n_z, \alpha ) \propto  e^{\alpha \cdot \int _{c_{min}(\sigma )}^{c_{max}(\sigma )} p(\sigma , c_z | b_z, s_l, n_z) dc_z}
$$

**Social parameter(s):** alpha [S] -- the actor's rationality/reliability parameter (infinity vs. 0); p(alpha) = .83 [S] -- the measured probability that a learner treats the actor as reasonable; and the confidence-utterance thresholds c_min/c_max for 'low', 'moderate' and 'high' confidence [S], which convert the actor's metacognitive belief c_z into the observed verbal signal (51% and 73% medians).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 direct learner | Bayesian belief updating from own observations only | 1 | R-squared vs. group means; Figure 11 fit = .38, average across figures = .22 |
| M2 pure-social learner | Bayesian inverse planning from the actor's bet only | 7 | R-squared; Figure 11 fit = .57, average = .46 |
| M3 integrative learner, no reliability attribution | Bayesian integrative inference, fixed decision noise | 1 | R-squared; Figure 11 = .99 but Figure 12 = .54; average = .59 |
| M4 fixed-reliability integrative learner | Bayesian integrative inference | 0 | R-squared; Figures 11 and 12 = .99; average = .79 |
| M5 flexibly-update-reliability integrative learner | Bayesian integrative inference | 0 | R-squared; average = .93 |
| M6 always-update-reliability integrative learner | Bayesian integrative inference | 0 | R-squared; Figure 11 = .74, Figure 12 = .17; average = .64 |
| M7 fully specified integrative learner | Bayesian integrative inference with nested theory of mind, reliability and confidence attribution | 0 | R-squared; Figures 11 and 12 = .99; average = .95 |

**Comparison metric:** R-squared (and MSE) of predicted vs. observed group means, per figure and averaged across figures (Table 5). No BIC, AIC, LOOIC, exceedance probability, cross-validation or LRT.

**Fitting method:** params-calculated-independently, then simulate-and-compare at the group level. Parameters were reused from Experiment 1 or measured in a separate 40-participant confidence-threshold elicitation, and p(alpha) was set to the proportion measured in this experiment's own debriefing question. Predictions were compared with condition-level mean responses; there was no individual-level fitting and no likelihood-based estimation.

**Fitted data:** self-report ratings (group-level mean estimates of horse x's chance of winning on a 0-100 continuum); participants' estimates of Zach's hidden results table and their debriefing reliability rating served as measured model inputs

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

**Population:** Healthy adults, general online population (Amazon Mechanical Turk) (Mean age 26 years; exact range not reported)

**Sample size:** N=80 (mean age 26 years, 59% female), 40 randomly assigned to each of the high- and low-confidence conditions; recruited on Amazon Mechanical Turk, 6-9 min, small payment. Exact age range not reported. A separate 40-participant sample supplied the confidence-utterance thresholds.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Our experimental scenario provided a simple domain for measuring social information integration where the situation makes the nature of the actor's attributes transparent
- exploring more complicated situations where these assumptions no longer hold may expose additional complexity of people's naturalistic social reasoning
- across the four experiments the participants' knowledgeability from direct evidence was held constant
- the general conception of reliability is likely richer than was exposed in our experimental set-up, gradation in reliability was limited by the four-point scale we used to assess it, and we then further binned responses into two categories
- our model treated reliability as simply the noise of a person's decision rule
- the learner's understanding of the actor's knowledge and prior beliefs was constrained in our experiments, and we assumed learners thought the actor shared their prior distribution over horse skill and assumed common knowledge of the causal structure of the domain
- in our experiments we restricted the 'communication' to an actor's goal-directed action, whereas actors are often learner-oriented, interacting with the learner with communicative, pedagogical, or nefarious intent
- we haven't addressed the quantitative dynamics of integrating information from multiple actors
- people may in fact have a finely graded sense of others' confidence and their initial attributions to them may reflect this, however we simplify our discussion by assuming that participants only thought Zach had high or low confidence.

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

- how_model_fit (HIGH confidence in the description, flagged because it does not map onto the schema's categories: params-calculated-independently plus group-level simulate-and-compare, never individual-level-fit); wc_rule4 (MEDIUM -- no MLE or Bayesian fitting; parameters measured in independent elicitations, which is why 'Partial' rather than 'No'); wc_rule10 (MEDIUM -- code is stated to be freely available at probmods.org/v1/lfz.html, no data availability statement); sample_size demographics (LOW-MEDIUM -- mean age 26 and 59% female are reported identically for Experiments 2 and 3, so one may be a copy error in the paper); model_class (MEDIUM -- our categorization, though it follows the paper's own alignment with inverse-planning accounts).

---

Study ID `75e9a8aefbec06087_s2` · [Open this study on the review website](../index.html#paper/hawthornemadell2019b)
