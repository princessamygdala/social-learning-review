# Hawthorne-Madell et al. (2019), Study 3 of 4

**Reasoning about social sources to learn from actions and outcomes**

Hawthorne-Madell, D., & Goodman, N. D. (2019). Reasoning about social sources to learn from actions and outcomes. Decision, 6(1), 17-60. https://doi.org/10.1037/dec0000088

2019 · peer-reviewed journal · [DOI: 10.1037/dec0000088](https://doi.org/10.1037/dec0000088)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](hawthornemadell2019a.md) · [Study 2](hawthornemadell2019b.md) · Study 3 · [Study 4](hawthornemadell2019d.md)

Tags: online, Healthy adults, Cognitive science

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether a social source's low-confidence bet that agrees with the learner's strong direct evidence paradoxically lowers her estimate relative to baseline, as predicted when learners spontaneously attribute confidence to the source.

**Study focus (LLM generated):** Learning from advice: the paradoxical effect of social evidence, in which a source's bet that agrees with the learner's own strong evidence lowers rather than raises her belief in that outcome. The experiment tests whether this arises because learners spontaneously attribute confidence to a source who does not state it, by explicitly providing low versus high confidence on maximally consistent trials where the learner had seen the queried horse win all five of her races.

**Task description:** The procedure resembled Experiment 2 but focused on maximally consistent trials in which the participant had seen the queried horse win all five of her races and the fictional previous participant, who had seen 10 races, also bet on that horse. After the baseline trials participants saw three 'alternatives' trials establishing the low, moderate and high confidence levels, then the two critical trials (the actor betting on horse x with low confidence and with high confidence) interspersed among filler consistent trials, for eight post-baseline trials in total.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Joint: other (Zach's bet on horse x plus his stated low or high confidence) and world (own record of horse x winning all five observed races) |
| Target (learns about) | Primarily world (horse x's latent skill); secondarily other (Zach's unobserved evidence, reliability and, when unstated, his confidence) |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | none free (measured: p(s_l) prior, α values, confidence thresholds, p(α) = .85, p(σ) = .53) |
| Y, fit to | self-report ratings (group-level mean estimates of horse x's chance of winning on a 0-100 continuum); debriefing reliability ratings and the separately elicited confidence attributions served as measured model inputs |

## Computational level

**Players:** Single agent (participant), dyadic-observational (one fictional social source, 'Zach', who is described as a previous participant but never actually interacts)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Mentalizing and social inference; Source credibility and expertise; Social cue integration; Confidence and information weighting; Belief and knowledge inference

**Agent goal:**

- Prediction: Predicting horse x's chance of winning after strong direct evidence (5/5 wins) combined with Zach's consistent bet at low versus high confidence.
- Inference: Inferring, from Zach's stated (or spontaneously attributed) confidence and his reliability, how strongly his own unseen observations supported his bet.

**Partner type:** artificial (The same fictional scripted previous participant 'Zach', betting with low, moderate or high stated confidence; no interaction.)

**Setting:** online

**Stimuli:** Tables of head-to-head race results between two randomly named fictional horses; a speech bubble in which Zach states his bet, that he saw 10 races, and his low, moderate or high confidence; an obscured results table for Zach; a 0-100 'certainly will / certainly won't' response continuum

### Main results and effect sizes

- Paradoxical integration confirmed: when the actor bet on horse x with low confidence and the participant had seen horse x win all five races, participants judged horse x's chances WORSE than in the corresponding baseline trial with no social evidence (t(39) = 2.5, one-sided)
- With high confidence there was no such effect (t(39) = -0.83, n.s.), and high-confidence bets produced higher estimates than low-confidence bets (t(39) = 3.9), replicating the Experiment 2 main effect
- The paradoxical effect appeared only among participants who judged the actor reasonable (t(33) = 3.5) and not among those who did not (t(5) = -0.42); the same pattern held retrospectively in the Experiment 1 data (reasonable t(118) = 3.8; unreasonable t(40) = 1.0)
- The integrative learner without confidence attribution could not reproduce the effect (R-squared = .85, MSE = 3.7e-3), whereas the fully specified integrative learner that spontaneously attributes confidence did (R-squared = .97, MSE = 1.4e-4)
- Across the combined confidence-by-reasonableness panel including the Experiment 1 unspecified-confidence data, the fully specified model achieved R-squared = .90, MSE = 9.2e-4; refitting it to the Zach-inconsistent trials of Experiment 1 gave R-squared = .94
- In the Experiment 1 data with no confidence cue, participants' mean estimate fell between the high- and low-confidence conditions, consistent with a mixture of learners attributing high and low confidence; a separate 40-participant elicitation found 53% (21/40) spontaneously attributed high confidence
- 85% of participants in this experiment judged the actor reliable

**Effect sizes:**

- Model-vs-group-mean fits: R-squared = .85 (MSE = 3.7e-3) for the integrative learner without confidence attribution; R-squared = .97 (MSE = 1.4e-4) for the fully specified model on the same data; R-squared = .90 (MSE = 9.2e-4) for the combined Figure 14 panel; R-squared = .94 for the refit to Experiment 1's inconsistent trials. All behavioral comparisons are reported as one-sided t statistics only (t(39) = 2.5, t(39) = -0.83, t(39) = 3.9, t(33) = 3.5, t(5) = -0.42, t(118) = 3.8, t(40) = 1.0) with no Cohen's d, r, eta-squared, BF or odds ratios, and no means or SDs given for the critical comparisons.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (Zach, a fictional 'previous participant'). Source type (non-social): world (a table of five observed head-to-head race results in which horse x won all five). [social] |
| Source content | action/policy (Zach's bet on horse x) plus state (mental state; his stated low, moderate or high confidence). Source content (non-social): outcome (the learner's own observed race results). [social] |
| Target type | world (horse x's latent skill). Target type (social): other (Zach's unobserved evidence, his reliability and, in the unspecified-confidence comparison, his confidence). [non-social] |
| Target content | state (world state; horse x's latent skill). Target content (social): state (mental state; the hidden race record implied by his bet and confidence) and trait (his reliability). [non-social] |

## Algorithmic level

**Winning model:** Fully specified integrative learner (M7), zero free parameters: the Experiment 2 confidence model p(s_l | sigma, b_z, n_z, k_l, n_l, alpha) proportional to p(sigma | b_z, s_l, n_z, alpha) * p(b_z | s_l, n_z, alpha) * p(k_l | s_l, n_l) * p(s_l), with the learner population additionally treated as a mixture over spontaneously attributed reliability (p(alpha) = .85 here) and spontaneously attributed confidence (p(sigma) = .53), and reliability updated only under strong evidence

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian generative-model inference (nested/hierarchical Bayesian inversion; binomial observation likelihood, softmax action likelihood, threshold-semantics likelihood for the confidence utterance, mixture over attributed actor attributes), implemented in Church with exact inference

**Class:** Inverse planning and trait inference with spontaneous attribute filling-in: recovering an actor's latent evidence, confidence and reliability from a sparse action, then integrating that recovered social evidence with direct evidence about the same latent world variable

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- The same seven measured parameters, zero free: the empirically derived horse-skill prior p(s_l); alpha = infinity for a reasonable actor and alpha = 0 for an unreasonable one [S]; the confidence utterance thresholds of 51% (moderate) and 73% (high) measured in the Experiment 2 elicitation [S]; p(alpha) = .85 [S], the proportion of this experiment's participants who judged the actor reliable; and p(sigma) = .53 [S], the proportion spontaneously attributing high confidence, measured in a separate 40-participant modified version of Experiment 1 in which 21 of 40 participants said the actor had high confidence in a two-alternative forced choice on one random trial. For the model applied to Experiment 1 the prior probability of reliability was taken from that experiment.

**Update rule (LLM generated):**

$$
p(s_l | \sigma , b_z, n_z, k_l, n_l, \alpha ) \propto  p(\sigma  | b_z, s_l, n_z, \alpha ) p(b_z | s_l, n_z, \alpha ) p(k_l | s_l, n_l) p(s_l)
$$

**Social term (LLM generated):**

$$
p(b_z | s_l, n_z, \alpha ) = \Sigma _{k_z} p(b_z | n_z, k_z, \alpha ) p(k_z | s_l, n_z)
$$

**Social parameter(s):** alpha [S] -- the actor's rationality/reliability parameter; p(alpha) = .85 [S] -- the measured probability a learner treats the actor as reasonable; p(sigma) = .53 [S] -- the measured probability a learner spontaneously attributes high rather than low confidence when none is stated; and the confidence-utterance thresholds [S] that link the actor's metacognitive belief to the verbal signal.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 direct learner | Bayesian belief updating from own observations only | 1 | R-squared vs. group means; Figure 13 fit = 0, Figure 14 fit = .35 (Table 5 lists .35 for Figure 14 and 0 for Figure 12 for this model); average = .22 |
| M2 pure-social learner | Bayesian inverse planning from the actor's bet only | 7 | R-squared; average = .46 |
| M3 integrative learner, no reliability attribution | Bayesian integrative inference, fixed decision noise | 1 | R-squared; Figure 13 = .85, Figure 14 = .35; average = .59 |
| M4 fixed-reliability integrative learner (no confidence attribution) | Bayesian integrative inference | 0 | R-squared; Figure 13 = .85, Figure 14 = .86; average = .79 |
| M5 flexibly-update-reliability integrative learner (no confidence attribution) | Bayesian integrative inference | 0 | R-squared; Figure 13 = .85, Figure 14 = .86; average = .93 |
| M6 always-update-reliability integrative learner | Bayesian integrative inference | 0 | R-squared; Figure 13 = .85, Figure 14 = .86; average = .64 |
| M7 fully specified integrative learner (reliability and confidence attributed) | Bayesian integrative inference with nested theory of mind | 0 | R-squared; Figure 13 = .97, Figure 14 = .90; average = .95 |

**Comparison metric:** R-squared (and MSE) of predicted vs. observed group means, per figure and averaged across figures (Table 5); the critical comparison is between the integrative learner without confidence attribution (R-squared = .85) and the fully specified model (R-squared = .97) on the same data. No BIC, AIC, LOOIC, exceedance probability, cross-validation or LRT.

**Fitting method:** params-calculated-independently, then simulate-and-compare at the group level. All parameters were reused from Experiments 1 and 2 or measured in a separate 40-participant confidence-attribution elicitation, and p(alpha) was set to the proportion measured in this experiment's own debriefing. Predictions were compared with condition-level means; no individual-level or likelihood-based fitting.

**Fitted data:** self-report ratings (group-level mean estimates of horse x's chance of winning on a 0-100 continuum); debriefing reliability ratings and the separately elicited confidence attributions served as measured model inputs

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

**Sample size:** N=40 (mean age 26 years, 59% female); recruited on Amazon Mechanical Turk, 6-9 min, small payment. Exact age range not reported. A separate 40-participant sample supplied the spontaneous confidence-attribution proportion (21/40 = 53%).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Our experimental scenario provided a simple domain for measuring social information integration where the situation makes the nature of the actor's attributes transparent
- exploring more complicated situations where these assumptions no longer hold may expose additional complexity of people's naturalistic social reasoning
- across the four experiments the participants' knowledgeability from direct evidence was held constant
- the general conception of reliability is likely richer than was exposed in our experimental set-up, gradation in reliability was limited by the four-point scale we used to assess it, and we then further binned responses into two categories
- our model treated reliability as simply the noise of a person's decision rule
- people may in fact have a finely graded sense of others' confidence and their initial attributions to them may reflect this, however we simplify our discussion by assuming that participants only thought Zach had high or low confidence
- the model itself does not specify what circumstances will lead learners to update their estimate of adviser attributes, we make the auxiliary hypothesis that this happens in our setting only when explicit and strong evidence is available
- the learner's understanding of the actor's knowledge and prior beliefs was constrained in our experiments
- in our experiments we restricted the 'communication' to an actor's goal-directed action.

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

- how_model_fit (HIGH confidence in the description, flagged because it does not map onto the schema's categories); wc_rule4 (MEDIUM -- no MLE or Bayesian fitting reported; parameters measured in independent elicitations, hence 'Partial' not 'No'); wc_rule10 (MEDIUM -- code freely available at probmods.org/v1/lfz.html, no data availability statement); main_result and effect_size (MEDIUM -- the reasonable/unreasonable dissociation rests on a subgroup with 5 degrees of freedom, so the reported contrast is very weakly powered); sample_size demographics (LOW-MEDIUM -- identical to those reported for Experiment 2); the Table 5 per-figure R-squared values for M1-M6 on Figures 13 and 14 (MEDIUM -- read from a table whose column header note refers to 'Tables 2 and 3' where the text describes Tables 3 and 4, indicating at least one labelling error in that table).

---

Study ID `75e9a8aefbec06087_s3` · [Open this study on the review website](../index.html#paper/hawthornemadell2019c)
