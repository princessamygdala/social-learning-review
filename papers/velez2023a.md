# Vélez et al. (2023)

**Teachers recruit mentalizing regions to represent learners' beliefs**

Vélez, N., Chen, A. M., Burke, T., Cushman, F. A., & Gershman, S. J. (2023). Teachers recruit mentalizing regions to represent learners' beliefs. Proceedings of the National Academy of Sciences, 120(22), e2215015120. https://doi.org/10.1073/pnas.2215015120

2023 · peer-reviewed journal · [DOI: 10.1073/pnas.2215015120](https://doi.org/10.1073/pnas.2215015120)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How teachers decide what information to communicate, specifically whether their example selection is explained by a model that maximizes the learner's belief in the correct answer and whether mentalizing regions (TPJ, MPFC) track learners' beliefs during teaching.

**Study focus (LLM generated):** Pedagogical evidence selection (teaching): how teachers decide what information to communicate by representing a learner's beliefs and how those beliefs will change with each example, and where that represented learner belief is instantiated in the mentalizing network. The scanned participant occupies the TEACHER role and reasons about a learner's belief updating; the participant is not themselves the learner.

**Task description:** Twenty-eight participants were scanned while playing the role of teachers: for each of 40 four-alternative multiple-choice questions (each option a 6x6 pixel drawing, correct answer marked with a gold border), they gave up to three examples by revealing the location of individual light blue squares of the correct answer, which they were told would later be shown to other participants who would have to pick the correct option. After each example they saw the display as a learner would see it and rated on a 1-5 scale how likely learners would be to answer correctly. In a separate, non-scanned online sample, 140 learners were later shown the examples that teachers had actually selected, in sequence, and placed bets (sliders summing to 100 chips) on which of the four drawings was correct.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (a human teacher); the examples that teacher chose to reveal. The scanned participant is the source of this evidence, not its recipient; they receive no feedback of their own. |
| Target (learns about) | World; which of four abstract drawings is the correct/rewarded answer. For the scanned teacher, the represented quantity is instead the learner's mental state (posterior belief in the correct answer). |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | omega_info (weight on the learner's belief in the correct answer), omega_cost (weight on cursor movement cost), omega_speaker (weight on contour preference) |
| Y, fit to | choice behavior (which square of the correct answer the teacher chose to reveal on each of three test trials per question, 40 questions). The teachers' 1-5 belief ratings and the online learners' bets were NOT fitted by the computational model; they were analyzed with mixed-effects linear regressions and, for the learners' bets, used to construct an alternative set of fMRI parametric regressors (GLM 2). |

## Computational level

**Players:** Single agent in the scanner (participant as teacher), dyadic and asynchronous (examples directed at a future, absent human learner; no live interaction, no feedback to the teacher). Separately, 140 online learners each received examples from an average of 27.7 different teachers (range 23-28), with each teacher's examples for a given question seen by a mean of 5 learners (range 5-6).

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Instruction and teaching; Belief and knowledge inference

**Agent goal:**

- Prediction: Rating after each example how likely learners will be to pick the correct answer (1-5), which tracked the actual performance of the independent learner sample.
- Action / policy: Selecting which light-blue square of the correct answer to reveal on each of three test trials per question, modeled as softmax over a utility combining informational value to the learner, movement cost and contour preference.
- Simulation / planning: Anticipating how a learner's belief distribution over the four drawings will change with each candidate example (literal learner posterior and KL-divergence belief update) in order to choose the most informative square to reveal.

**Partner type:** human (Teachers were told their examples would be shown to future participants, and an independent sample of 140 MTurk learners was in fact tested on those examples; there was no live interaction and teachers received no feedback from learners.)

**Setting:** lab

**Stimuli:** Abstract 6x6 pixel drawings (light blue figures on dark blue background) as four-alternative multiple-choice options; a 6x6 dark gray 'canvas' on which the teacher reveals individual squares as examples; cursor moved with a button box; 1-5 Likert rating screen. Localizer task used short verbal stories (false-belief vs. false-photograph/physical representations). Learner task used black-on-white versions of the same drawings with betting sliders.

### Main results and effect sizes

- Model comparison: teaching choices were best described by the full LITERAL-learner model, which weights the informational value to a literal learner plus the teacher's movement costs plus the teacher's idiosyncratic preference for contour examples (protected exceedance probability > 0.999 in random-effects Bayesian model selection over 12 models).
- Literal-learner models beat pedagogical (recursive) learner models and belief-free models for individual participants across every matched coefficient configuration (SI Appendix, Fig. S4E; reported qualitatively, no per-participant BIC differences given in text).
- Learners converged on the correct answer as more examples were given (mixed-effects main effect of time: beta = 0.03, t = 4.751).
- Teachers' trial-by-trial predictions of learner performance tracked learners' actual belief in the correct answer, adjusting for time and random effects of teacher, learner and question (main effect of teachers' predictions: beta = 0.02, t = 4.6; time x teachers' predictions interaction: beta = 0.01, t = 7.2).
- Compared with models that only maximize the learner's belief, participants chose examples closer together (vs. pedagogical-learner simulation: Welch's t(6566) = -12.0; vs. literal-learner simulation: Welch's t(6567) = -13.0) and with fewer adjacent light blue squares, i.e. nearer the contours (Welch's t(6222) = -14.8 and t(6326) = -13.4 respectively).
- fMRI (GLM 1, model-based): all a priori ROIs except precuneus tracked the literal learner's posterior belief in the correct answer (one-sample t tests, Bonferroni p < 0.05/8); effect magnitudes shown only as bootstrapped 95% CIs in Fig. 5C, with no t values, betas or d reported in text.
- Bayesian model selection between GLMs: activity in bilateral TPJ, MMPFC and DMPFC was better explained by a GLM including learners' posterior belief and belief update than by a control GLM tracking only the number of examples presented; ACCg, RSTS and VMPFC were better explained by the control GLM (protected exceedance probabilities plotted in Fig. 5G, numerical values not given).
- The same pattern held with regressors derived from the human learners' average bets (GLM 2) and with Neurosynth-derived anatomical ROIs (SI Appendix, Fig. S7).
- Belief update (KL divergence): no region showed a positive correlation; several mentalizing regions correlated NEGATIVELY with the model-based belief update and were uncorrelated with the human-learner-derived belief update regressor. Model-based posterior belief and belief update regressors were correlated (Pearson r = 0.49) whereas the human-derived pair were not (r = -0.01).
- Whole brain (post hoc): the effect was largely confined to the a priori ROIs; bilateral ventrolateral prefrontal cortex was the only region outside the hypothesis space to survive FWE < 0.05, cluster extent > 10.

**Effect sizes:**

- Protected exceedance probability > 0.999 for the winning full literal-learner model. Mixed-effects standardized-scale betas: time on learner belief beta = 0.03 (t = 4.751); teachers' predictions beta = 0.02 (t = 4.6); time x prediction interaction beta = 0.01 (t = 7.2). Simulation-vs-behavior comparisons reported as Welch's t only: t(6566) = -12.0, t(6567) = -13.0 (movement cost), t(6222) = -14.8, t(6326) = -13.4 (contour preference). Regressor correlations: Pearson r = 0.49 (model-based posterior belief vs. belief update), r = -0.01 (human-derived); Spearman r = 0.29 (n examples vs. model belief) and r = 0.31 (n examples vs. human learner belief). NO effect sizes are reported for any fMRI ROI contrast: the paper gives only Bonferroni-corrected one-sample t tests and bootstrapped CIs in figures, with no t, beta, d or eta-squared values in text or supplement.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the teacher, another human) - examples deliberately chosen and communicated by a person [social] |
| Source content | action/policy - which of the light blue squares the teacher chose to reveal; under the pedagogical-learner family this is interpreted as an intentional, informative act, under the winning literal-learner family it is interpreted only as evidence [social] |
| Target type | world - which of four abstract pixel drawings is the rewarded (correct) answer [non-social] |
| Target content | stimulus / state (world state) - the identity of the correct option among the four alternatives [non-social] |

## Algorithmic level

**Winning model:** Full literal-learner utility model: U(d_t; h, omega, d_1..t-1) = omega_info * ln(P_L(h | d_1..t)) + omega_cost * C(d_t | d_t-1) + omega_speaker * S(d_t), with examples selected by softmax P(x) = exp(U(x)) / sum_x' exp(U(x')). P_L is a literal (single-step, non-recursive) Bayesian learner whose beliefs are uniform over options consistent with the examples shown; C is Manhattan cursor distance; S is a contour preference weight w_d = 9 - n_neighbors, normalized to sum to 1. Three free parameters (omega_info, omega_cost, omega_speaker), all fit per participant by MLE.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating over a discrete hypothesis space (literal-listener / Rational Speech Act-style pedagogical sampling; the pedagogical variants iterate the teacher-learner recursion to k = 10 steps), combined with a linear utility function and softmax choice rule.

**Class:** Utility maximization for evidence/example selection - choosing communicative actions that maximize a represented recipient's posterior probability of the target hypothesis (information-theoretic negative surprisal), traded off against motor cost and an idiosyncratic saliency preference. Not prediction-error learning: no error signal is computed and nothing is updated in the participant across trials.

**MB / MF / Bayesian:** Bayesian (model-based in the general sense: the teacher simulates a generative model of the learner's inference; no model-free RL component and no prediction-error term anywhere in the model space)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- omega_info [S] - weight on the informational value to the learner, i.e. on ln(P_L(h_true | d_1..t)), the represented learner's posterior belief in the correct answer (this is the social parameter); omega_cost - weight on the teacher's movement cost, the Manhattan distance from the cursor's current location to the candidate example; omega_speaker - weight on the teacher's idiosyncratic preference for examples with fewer adjacent light blue squares, i.e. examples on the contour of the target shape. All three constrained to be positive and fit per participant by fixed-effects maximum likelihood estimation. Mean fitted values are NOT reported numerically: SI Appendix, Fig. S4b shows only the distribution of best-fitting estimates for the winning literal-learner model against the closest-matched pedagogical model, and the text gives no means or SDs. A recursive depth of k = 10 was fixed (not fitted) for all pedagogical-learner models. The only numeric parameter values stated anywhere are the hand-set simulation values in SI Fig. S3b (omega_info = 5, omega_speak = 0, omega_cost = 0), which were used for illustration, not fitted.

**Update rule (LLM generated):**

```text
U(d_t; h, ω, d_{1..t−1}) = ω_info · ln(P_L(h | d_{1..t})) + ω_cost · C(d_t | d_{t−1}) + ω_speaker · S(d_t) [1]; examples selected by softmax P(x) = exp(U(x)) / Σ_{x′} exp(U(x′)) (main text, Results, 'Computational models', p. 4). Learner belief: 'Literal learner models assume that learners' beliefs are uniformly distributed across the options that are consistent with the examples provided; this model is equivalent to running a single iteration of the pedagogical learner model', where the pedagogical recursion is P_T(d; h) ∝ P_L(h|d) and P_L(h|d) ∝ P_T(d|h) (SI Appendix, 'Computational modeling: Teacher models')
```

**Social term (LLM generated):**

```text
ω_info · ln(P_L(h | d_{1..t})): the informational value to the learner, the negative surprisal of the represented learner's posterior belief in the target concept h after the examples shown so far (Eq. [1], main text p. 4; SI Appendix 'Teacher models')
```

**Social parameter(s):** omega_info [S]: the weight the teacher places on maximizing the learner's posterior belief in the correct answer. It scales a term computed from an explicit generative model of another mind (the literal learner's belief distribution), so it is the parameter that carries the mentalizing content; as omega_info approaches 0 the teacher chooses randomly, and as it grows the teacher deterministically picks the most informative example. Mean fitted value not reported. A secondary point of social interest is the family contrast itself: the winning family assumes a LITERAL (non-recursive) learner, so the fitted teachers did not perform recursive mentalizing.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Pedagogical learner, full (omega_info, omega_cost, omega_speaker) | recursive Bayesian pedagogy (k=10) + softmax utility | 3 | BIC -> log model evidence -> random-effects BMS protected exceedance probability |
| Pedagogical learner, omega_cost = 0 | recursive Bayesian pedagogy + softmax utility | 2 | BIC / PXP |
| Pedagogical learner, omega_speaker = 0 | recursive Bayesian pedagogy + softmax utility | 2 | BIC / PXP |
| Pedagogical learner, omega_cost = omega_speaker = 0 (info only) | recursive Bayesian pedagogy + softmax utility | 1 | BIC / PXP |
| Literal learner, full (omega_info, omega_cost, omega_speaker) - WINNING MODEL | literal-listener Bayesian belief updating + softmax utility | 3 | BIC / PXP > 0.999 |
| Literal learner, omega_cost = 0 | literal-listener Bayesian + softmax utility | 2 | BIC / PXP |
| Literal learner, omega_speaker = 0 | literal-listener Bayesian + softmax utility | 2 | BIC / PXP |
| Literal learner, omega_cost = omega_speaker = 0 (info only) | literal-listener Bayesian + softmax utility | 1 | BIC / PXP |
| Belief-free, cost + speaker preference | softmax utility, no belief representation | 2 | BIC / PXP |
| Belief-free, cost only | softmax utility, no belief representation | 1 | BIC / PXP |
| Belief-free, speaker preference only | softmax utility, no belief representation | 1 | BIC / PXP |
| Belief-free, all coefficients 0 (random example selection) | random choice baseline | 0 | BIC / PXP |

**Comparison metric:** Per-participant BIC (BIC = k*ln(n) - 2*L, with n = number of trials on which the participant successfully selected an example), converted to log model evidence as -0.5*BIC, entered into random-effects Bayesian model selection (Rigoux et al., 2014) to give protected exceedance probabilities, computed with the mfit package. The same -0.5*BIC / protected exceedance probability procedure was applied at the neural level to compare GLM 5 vs. GLM 6 within each ROI, using ROI-masked residual variance maps and the ccnl-fmri package.

**Fitting method:** individual-level-fit (fixed-effects maximum likelihood estimation of the omega coefficients separately for each participant), followed by random-effects Bayesian model selection at the group level for model comparison. Simulation-and-recovery was run separately on synthetic data generated from the best-fitting parameter values.

**Fitted data:** choice behavior (which square of the correct answer the teacher chose to reveal on each of three test trials per question, 40 questions). The teachers' 1-5 belief ratings and the online learners' bets were NOT fitted by the computational model; they were analyzed with mixed-effects linear regressions and, for the learners' bets, used to construct an alternative set of fMRI parametric regressors (GLM 2).

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (univariate GLM with model-derived parametric regressors), plus Bayesian model selection between whole GLMs within each ROI using BIC computed from residual variance. No MVPA, PPI, DCM or RSA.

**Analysis type:** both (primary hypothesis-driven analysis over 8 ROIs: 7 participant-specific functional mentalizing ROIs plus an anatomical ACCg ROI, Bonferroni corrected at p < 0.05/8; post hoc whole-brain analysis at p < 0.001 uncorrected, cluster extent > 10, and FWE < 0.05, cluster extent > 10; replication with Neurosynth-derived anatomical ROIs)

**Contrasts:**

- Parametric effect of the literal learner's posterior belief in the correct answer, P_L(h_true | d_1..t), at the 'Show example to learners' event (GLM 1): significant in ACCg, DMPFC, LTPJ, MMPFC, RSTS, RTPJ and VMPFC (Bonferroni p < 0.05/8)
- not significant in precuneus. No effect sizes reported.
- Parametric effect of the learner's belief update, D_KL(P_L, t || P_L, t-1), at the same event (GLM 1): no positive correlates anywhere
- several mentalizing regions negatively correlated.
- Same two parametric effects derived from human learners' average bets rather than the model (GLM 2): converging posterior-belief result
- belief-update regressor uncorrelated with activity.
- Posterior belief and belief update each estimated in separate GLMs (GLM 3, GLM 4) to rule out suppression: same pattern.
- GLM 6 (time + belief + belief update) vs. GLM 5 (time only), compared by protected exceedance probability within each ROI: GLM 6 wins in LTPJ, RTPJ, MMPFC, DMPFC
- GLM 5 wins in ACCg, RSTS, VMPFC.
- Localizer contrast used to define ROIs: Belief > Physical (false-belief vs. false-photograph stories
- t-contrast, p < 0.001 uncorrected, min cluster 10, relaxed to p < 0.01 then p < 0.05 where no suprathreshold voxels fell inside a hypothesis space).
- Post hoc whole-brain (GLM 1, posterior belief): effect largely confined to a priori ROIs
- bilateral ventrolateral prefrontal cortex the only additional region surviving FWE < 0.05, cluster extent > 10.

**Key regions:** Learners' posterior belief in the correct answer tracked in bilateral temporoparietal junction and middle and dorsal medial prefrontal cortex, the four regions where a belief-containing GLM also beat a time-only control GLM; anterior cingulate gyrus, right superior temporal sulcus and ventromedial prefrontal cortex showed the belief effect but were better explained by elapsed number of examples; precuneus showed no belief effect. No positive neural correlate of the learner's belief update was found anywhere, contrary to the authors' hypothesis. Bilateral ventrolateral prefrontal cortex was the only region outside the a priori hypothesis space to survive whole-brain FWE correction.

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Dorsomedial prefrontal cortex (DMPFC), identified in 28/28 | 4 | 54 | 32 |
| Left temporoparietal junction (LTPJ), identified in 28/28 | -54 | -60 | 24 |
| Middle medial prefrontal cortex (MMPFC), identified in 27/28 | 4 | 60 | 14 |
| Precuneus (PC), identified in 28/28 | 2 | -56 | 40 |
| Right superior temporal sulcus (RSTS), identified in 28/28 | 56 | -8 | -16 |
| Right temporoparietal junction (RTPJ), identified in 28/28 | 54 | -58 | 22 |
| Ventromedial prefrontal cortex (VMPFC), identified in 27/28 | 0 | 60 | -12 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T Siemens Prisma, multiband EPI; model-based univariate GLM with parametric regressors, participant-specific functional localizer ROIs, anatomical ACCg ROI, post hoc whole-brain) plus a separate online behavioral learner sample (Amazon Mechanical Turk).

**Population:** Healthy adult community volunteers (teachers: recruited from the Cambridge, MA community, right-handed, normal or corrected-to-normal vision; learners: online crowdworkers on Amazon Mechanical Turk). No clinical, developmental or comparative group. (Teachers: 18 to 40 eligible, mean age 22.1 years (SD 4.0), 17 of 28 female. Learners: age and sex not reported.)

**Sample size:** Teachers (fMRI): N = 28 analyzed (17 female; mean age 22.1, SD 4.0; range 18-40; right-handed, normal or corrected-to-normal vision; recruited from the Cambridge, MA community; paid \$80 plus a performance bonus). Two additional participants were excluded for excessive motion (at least four runs with > 2 mm translation or > 2 degrees rotation, including both localizer runs). Each teacher completed 40 questions x 3 test trials over 10 runs, plus 2 localizer runs. Learners (online, separate sample): N = 140 recruited on Amazon Mechanical Turk (paid \$2 plus up to \$5 bonus; median completion time 25 min); demographics for this sample are not reported. Seven teachers had one question excluded and one teacher had two questions excluded from the learner study because fewer than two hints had been provided.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- It remains an open question why teachers opted for these shortcuts in our task
- one possibility is that teachers' behavior in our task reflects the rational use of limited cognitive resources, e.g. teachers may have opted for this strategy to avoid exhaustively performing inference over all possible examples, or to ensure that their examples would be understood by a broad audience of learners of varying degrees of sophistication
- Unexpectedly, although we found neural correlates of teachers' representations of learners' beliefs, we did not find the hypothesized neural correlates of the learners' updating process, and this result demands further study
- it is possible that the specific period of time that we modeled, the moment when teachers observe the learner receiving their message, does not coincide with updating, in that teachers may project updates when they select examples, obviating the need to recompute them upon seeing those examples presented
- future work may explore these differences by employing tasks where teachers observe how learners respond to their examples sequentially, in a real-time social interaction
- while we have identified an important commonality in how learners' beliefs are represented in bilateral TPJ and MPFC, it is an open question how the computations implemented by each of these regions may differ from one another
- these results raise questions about whether TPJ and MPFC also play dissociable computational roles in teaching, and to what extent these computations overlap with other mentalizing tasks or with domain-general functions such as planning, and future work may address this question through the use of nonsocial controls
- our results suggest ways that existing models of teaching may be improved to better capture actual teaching behaviors, and we should take inspiration from a broader swath of models of communication to not only build normative theories of how teachers should select evidence, but also to identify what shortcuts they may take in doing so
- (supplement) functionally-defined ROIs come at a cost, in that the stimuli used in our localizer tasks may differ in dimensions beyond the presence of mental state content, and so the activations detected may be driven to some extent by condition differences that are specific to our localizer task.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | structural; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- eligibility_flag (LOW-MEDIUM confidence in the ruling itself; the 'learning over time' criterion is genuinely ambiguous here because the sequential belief updating is real but belongs to a simulated learner and to a separately tested offline sample, not to the scanned participant; the reasoning is spelled out in the field so a human reviewer can overrule it); model_params mean fitted values (HIGH confidence that they are absent - SI Fig. S4b plots distributions only and no numbers appear in text or supplement); effect_size for all neural results (HIGH confidence that none are reported; only Bonferroni-corrected t tests and figure CIs); coordinates_peak (HIGH confidence in the seven Table S1 values as transcribed - verified twice by independent text extraction of SI page 15 - but MEDIUM confidence in their interpretive status: they are averaged localizer-defined ROI peaks, not peaks of the belief effect, so they should not be treated as activation coordinates); learning_mode_description (MEDIUM; the schema assumes the modeled participant is the learner, and here the modeled participant is the teacher, so I recorded both the learner-side mode and the teacher's mentalizing target explicitly rather than forcing one); model_family and model_class (MEDIUM; the paper calls this a utility-maximization / pedagogy model and does not use a single canonical family name, so the family label is my synthesis of the equations in SI 'Teacher models'); wc_rule3 (MEDIUM; simulation is unambiguously present - SI Fig. S3b simulates from hand-set parameters and SI Fig. S4 simulates from fitted parameters - but the schematic in Fig. S4a places the simulation branch after fitting, so 'simulate before fitting real data' is satisfied in substance rather than in strict sequence); model_mb_mf (MEDIUM; 'Bayesian' is the correct schema value, but note the model is model-based in the sense of simulating a generative model of the learner, with no MB/MF RL dichotomy applicable); players and partner_type (MEDIUM; the learner is a real human but temporally and physically absent during scanning, which does not map cleanly onto either 'human partner' or 'simulated partner'); population_age_range for the 140 online learners (not reported at all).

---

Study ID `cee01ff3d67bf3513_s1` · [Open this study on the review website](../index.html#paper/velez2023a)
