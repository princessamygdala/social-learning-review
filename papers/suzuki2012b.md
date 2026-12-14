# Suzuki et al. (2012), Study 2 of 2

**Learning to simulate others' decisions**

Suzuki, S., Harasawa, N., Ueno, K., Gardner, J. L., Ichinohe, N., Haruno, M., Cheng, K., & Nakahara, H. (2012). Learning to simulate others' decisions. Neuron, 74(6), 1125-1137. https://doi.org/10.1016/j.neuron.2012.04.030

2012 · peer-reviewed journal · [DOI: 10.1016/j.neuron.2012.04.030](https://doi.org/10.1016/j.neuron.2012.04.030)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 9

Studies in this paper: [Study 1](suzuki2012a.md) · Study 2

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether participants' own value-based choices in the Control bandit task are captured by an RL model combining learned reward probability and displayed magnitude, providing the reference signals (reward prediction error, vmPFC) against which the simulated-other's process is compared.

**Study focus (LLM generated):** Non-social reference task of the same fMRI experiment: individual reward-probability learning in a two-armed probabilistic bandit, used to establish the participant's own valuation and reward-prediction-error signals so that they can be compared voxelwise with the simulated-other's signals from the Other task. This row exists so the self/non-social comparison condition is represented; it is not itself a social learning study.

**Task description:** On each of 90 trials participants chose between two fractal stimuli whose reward magnitudes were displayed numerically and randomized trial by trial; the rewarded stimulus was then revealed. One stimulus carried a fixed reward probability of 0.75 and the other 0.25, unknown to participants, so the probability had to be learned across trials to maximize earnings.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | self/world; own binary reward outcome on the chosen fractal |
| Target (learns about) | world; the reward probability attached to each fractal stimulus |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | η (learning rate), choice stochasticity; plus a risk parameter included per subject only when it improved AIC (3 for those subjects) |
| Y, fit to | choice behavior (trial-by-trial binary choices between the two fractals) |

## Computational level

**Players:** Single agent (participant); no other agent present; purely individual decision making

**Agent constellation:** Individual

**Topic (LLM generated):** uncategorized

**Agent goal:**

- Prediction: Predicting which of the two fractal stimuli will be rewarded on the current trial.
- Evaluation: Updating each stimulus's reward probability from the participant's own reward prediction error and combining it with the displayed magnitude to compute value (Q = p x R), with an optional risk parameter.
- Action / policy: Choosing the stimulus that maximizes expected points on each trial (sigmoid over value difference).

**Partner type:** none (No other agent; individual reward learning for own points.)

**Setting:** lab

**Stimuli:** Two abstract fractal stimuli per trial with numerically displayed, trial-wise randomized reward magnitudes; gray frame marking the participant's choice; binary reward feedback revealing the rewarded stimulus

### Main results and effect sizes

- The full RL model, which multiplies learned reward probability by the displayed reward magnitude, fit choices better than variants using reward probability alone (PR) or reward magnitude alone (MG) (paired t test over subject-wise AIC distributions)
- The RL model predicted 91.17% (SEM 0.98) of subjects' choices; median pseudo-R-squared = 0.725 (IQR 0.628-0.786) versus 0.313 for PR and 0.202 for MG
- A variant computing value as F(p, risk) x magnitude fit significantly worse than the RL model (data not shown by the authors)
- Participants were risk-averse: they chose the higher-probability stimulus more often than its 0.75 probability warranted (two-tailed t test); 23 of 36 subjects were classified risk-averse by model fit, versus only 3 of 36 in the Other task
- Own reward prediction error at outcome tracked BOLD in right vmPFC (t = 3.95) and in right ventral striatum (t = 4.48, assessed in a locally registered striatal space)
- Own reward probability at decision tracked BOLD in left vmPFC (t = 4.11) and right insula (t = 4.81)
- The vmPFC ROIs defined by these Control-task variables were also significantly modulated by the Other-task variables (own reward probability and sRPE), and vice versa, supporting a shared self/simulated-other representation
- Ventral striatum showed no significant modulation by the Other-task variables: subject's reward probability in the Other task (n.s.), sRPE (n.s.), alongside the significant Control-task effect, so the striatal RPE signal did not generalize to the simulated other

**Effect sizes:**

- Median pseudo-R-squared = 0.725 (RL) versus 0.313 (PR) and 0.202 (MG); choice prediction accuracy 0.9117 (SEM 0.0098). Peak t statistics only for the imaging results (vmPFC RPE t = 3.95; ventral striatum RPE t = 4.48; vmPFC reward probability t = 4.11; insula t = 4.81). No standardized effect sizes (d, r, eta-squared) are reported for the Control task; model comparisons are reported as paired t tests over AIC distributions without an accompanying standardized measure.

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (the participant's own choice and its consequence) [non-social] |
| Source content | outcome (binary reward on the chosen fractal, with a visibly displayed reward magnitude) [non-social] |
| Target type | world (the stimulus-reward contingency) [non-social] |
| Target content | stimulus (the reward probability attached to each fractal), used to select an action/policy [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner reinforcement learning on reward probability with magnitude-weighted value and a risk transform: Q_S(A) = R_S(A) * p_S(A), with p_S(A) replaced by the non-linear risk transform F(p, risk) = max(min(risk * (p - 0.5) + 0.5, 1), 0) where that improved fit; choice probability q_S(A) = f(Q_S(A) - Q_S(B)) with sigmoid f(z) = 1/(1 + exp(-z/sigma)); reward prediction error delta_S = r_S - p_S(A) with update p_S(A) <- p_S(A) + eta * delta_S. Median fitted values: eta = 0.084, choice stochasticity = 0.121, risk parameter = 1.388.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / Q-learning reinforcement learning on reward probability, with a multiplicative magnitude-by-probability value function, a piecewise-linear risk transform and a sigmoid (softmax) choice rule

**Class:** Prediction error learning of an environmental contingency, feeding a risk-sensitive value computation and probabilistic action selection

**MB / MF / Bayesian:** MF - a standard model-free Rescorla-Wagner update of reward probability from experienced outcomes, with no transition or agent model. The paper does not use the MB/MF terminology.

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- eta - learning rate on the reward prediction error (median 0.084; IQR 0.054-0.099); choice stochasticity parameter of the sigmoid (median 0.121; IQR 0.091-0.202); risk parameter of the non-linear probability transform (median 1.388; IQR 1.000-2.700; values below 1 = risk-averse, above 1 = risk-prone; included per subject only when it improved AIC). No social parameters. Greek symbols for the stochasticity and risk parameters could not be recovered from the text extraction; the learning rate is written eta in the paper.

**Update rule (LLM generated):**

$$
Q_S(A) = R_S(A) \cdot  p_S(A)
$$

**Social parameter(s):** None. The Control task contains no social parameter by design: it is the non-social reference condition against which the simulated-other's parameters of the Other task are compared.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RL (value = reward probability x reward magnitude, with optional risk transform) - WINNER | Rescorla-Wagner/Q-learning with sigmoid choice rule and risk transform | 2 without risk parameter (learning rate eta, choice stochasticity), 3 with it; risk parameter included per subject only when it improved AIC | Better AIC than PR and MG (one-tailed paired t test over subject-wise AIC distributions, p < 0.01 as reported in Figure 1D); median pseudo-R-squared 0.725; choice prediction accuracy 91.17% |
| PR (value = reward probability only; reward magnitude ignored) | Rescorla-Wagner/Q-learning with sigmoid choice rule | 2 (learning rate, choice stochasticity); risk parameter fixed at 1.000 across quartiles | Worse AIC than RL; median pseudo-R-squared 0.313 |
| MG (value = reward magnitude only; reward probability ignored, so no learning) | Non-learning value/softmax model | 1 (choice stochasticity; no learning rate, no risk parameter) | Worse AIC than RL; median pseudo-R-squared 0.202 |
| RL variant with value computed as F(p, risk) alone (risk-transformed probability without magnitude) | Rescorla-Wagner/Q-learning variant | not stated | Fit significantly worse than the RL model; the authors report this as 'data not shown' |

**Comparison metric:** AIC (subject-wise and total) with one-tailed paired t tests over the AIC distributions; pseudo-R-squared reported descriptively. The Bayesian exceedance-probability analysis in Table S2 was applied to the Other-task models only, not to the Control-task models.

**Fitting method:** individual-level-fit; maximum likelihood, minimizing the negative log likelihood with MATLAB fminsearch, 50 restarts from randomly generated initial values per subject and model; per-subject inclusion of the risk parameter decided by AIC

**Fitted data:** choice behavior (trial-by-trial binary choices between the two fractals)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors for reward probability at decision and reward prediction error at outcome, derived from the fitted RL model), whole-brain random-effects GLM in BrainVoyager QX 2.1, plus leave-one-out cross-validated ROI analyses and a bespoke locally registered striatal analysis

**Analysis type:** both - whole-brain random-effects GLM with family-wise-error cluster-level correction (p < 0.05), followed by leave-one-out cross-validated ROI analyses; the ventral striatum was assessed in a separately registered striatal space

**Contrasts:**

- Own reward prediction error at OUTCOME (parametric): right vmPFC, BA 10/32 (t = 3.95)
- right ventral striatum (t = 4.48
- local registration to a striatum-normalized space)
- Own reward probability at DECISION (parametric): left vmPFC, BA 10/32 (t = 4.11)
- right insula (t = 4.81)
- Cross-validated ROI cross-test: the Control-task vmPFC ROIs were significantly modulated by the Other-task variables (own reward probability and sRPE) and vice versa (p < 0.05 or p < 0.005)
- Ventral striatum ROI tested against Other-task variables: subject's reward probability in the Other task n.s., sRPE n.s., reward probability in the Control task n.s. (only the Control-task RPE effect was significant)
- Robustness: vmPFC effects survived adding reward magnitude, value and reward probability of the chosen stimulus as confound regressors

**Key regions:** Own reward prediction error in ventromedial prefrontal cortex and ventral striatum; own reward probability at decision in vmPFC and insula. The vmPFC voxels overlap those carrying the simulated-other's reward prediction error in the Other task, whereas the ventral striatum signal is specific to self-learning and does not extend to the simulated other.

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| reward prediction error - vmPFC (BA 10/32, right) | 6 | 53 | -2 |
| reward probability - vmPFC (BA 10/32, left) | -6 | 56 | 1 |
| reward probability - insula (right) | 45 | -16 | 7 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (4 T; model-based fMRI with parametric regressors) plus computational modeling of choice behavior

**Population:** healthy adults (university-age Japanese community sample; no clinical group) (20-35 years (mean 22.6, SD 4.0) for the 39 scanned fMRI participants)

**Sample size:** N = 36 analyzed in the fMRI experiment (39 scanned; 3 excluded as choice-behavior outliers by Thompson's test, p < 0.01). Same participants as the Other-task row: each subject completed both tasks, 90 trials each, in counterbalanced order. Of the 39 scanned: 11 female, 28 male; age range 20-35 years; mean 22.6, SD 4.0.

**Publication type:** peer-reviewed journal

**Preregistered:** No - no preregistration statement appears in the paper or supplement (2012 Neuron article)

**Code / repository:** not reported

**Limitations (from the paper):**

- "As the other's choice behavior in this study was only related to a specific personality or psychological isotype, being risk neutral, it will be interesting to see whether and how the sAPE is modified to facilitate learning about the other depending on different personality or psychological isotypes of the other"
- "because we chose to investigate the sAPE as a general signal, learning about the nature of the other's risk behavior or risk parameters in our model was treated as secondary, being fixed in all trials. However, subjects might have learned the other's risk parameter and/or adjusted their own risk parameter over the course of the trials. How these types of learning complement simulation learning examined in the present study shown here will require further investigation"
- "It remains to be determined how the simulated-other's reward and action prediction error signals are utilized and modified when task complexity is increased"
- "As this paradigm involved observing the other without directly interacting with them, we were able to focus on the most basic form of simulation learning" (authors frame the absence of interaction as a scope restriction rather than an explicit limitation)
- "the explained variance was relatively small" for the vmPFC-learning-rate correlation (r-squared = 0.124)

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | general; source |
| Neural | shared |

## Fields flagged low or medium confidence

- model_mb_mf - MEDIUM: the paper does not classify the model; MF is inferred from the standard Rescorla-Wagner update on reward probability with no transition or agent model.
- model_params - MEDIUM: numeric values from Table S1 are HIGH confidence, but the Greek symbols for the choice-stochasticity and risk parameters were lost in the PDF-to-text conversion of both the main text and the supplement. The learning-rate symbol is eta (HIGH).
- all_models_tested (n_params) - MEDIUM: parameter counts inferred from the equations and from the pattern of dashes in Table S1, not stated explicitly; the risk parameter was included on a per-subject basis.
- coordinates_peak (ventral striatum) - HIGH that no coordinates exist: Table 2 lists the ventral striatum row with '(local registration)' in place of hemisphere/BA/x/y/z, and Figure S3 confirms a bespoke striatal space was used.
- wc_rule3 - MEDIUM: no simulation of the Control-task candidate models before fitting is described anywhere, hence No under the hard rule.
- wc_rule8 - MEDIUM: validation consists of choice-prediction accuracy (91.17%) and pseudo-R-squared rather than a formal posterior predictive check.
- wc_rule10 - MEDIUM: no data or code availability statement was found in the main text or supplement; absence of a statement is not confirmed non-sharing.
- effect_size - MEDIUM: no standardized effect sizes are reported for this task; only pseudo-R-squared, accuracy percentages and peak t statistics.
- study_focus / row existence - MEDIUM: the paper labels this a 'Control task' within a single experiment rather than a numbered study; the row exists by the settled granularity rule, not because the paper numbers it.

---

Study ID `47134f0e37d266965_s2` · [Open this study on the review website](../index.html#paper/suzuki2012b)
