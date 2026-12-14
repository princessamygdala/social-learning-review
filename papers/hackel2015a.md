# Hackel et al. (2015)

**Instrumental learning of traits versus rewards: dissociable neural correlates and effects on choice**

Hackel, L. M., Doll, B. B., & Amodio, D. M. (2015). Instrumental learning of traits versus rewards: Dissociable neural correlates and effects on choice. Nature Neuroscience, 18(9), 1233-1235. https://doi.org/10.1038/nn.4080

2015 · peer-reviewed journal · [DOI: 10.1038/nn.4080](https://doi.org/10.1038/nn.4080)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 10

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether people encode trait-level information (a target's generosity) beyond reward value through feedback-based instrumental learning, whether the two learning signals have dissociable neural correlates, and whether learned traits guide choices across contexts.

**Study focus (LLM generated):** trait inference / impression formation through instrumental feedback: learning a partner's generosity (proportion of an available pool shared) separately from the reward magnitude they deliver, and whether trait knowledge generalizes to a non-economic partner choice

**Task description:** Participants chose between two of four ostensible previous human participants (or, on interleaved trials, two of four slot machines) and then saw both the points shared with them and the point pool that had been available, so that reward magnitude and generosity (proportion shared) were orthogonal by design. In a subsequent test phase pools were displayed before choice and no feedback was given, and after scanning participants rated how much they wanted each human target as a partner for a non-economic cooperative puzzle task.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (ostensible human partner) or world (slot machine); points shared/paid out relative to the displayed point pool |
| Target (learns about) | target's trait-level generosity (proportion shared) and target's cached reward value; for human targets, the partner's disposition |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, w, β_Train, β_Test |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (4 ostensible human targets and 4 slot machines; two targets shown per trial)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Affective, moral and prosocial learning; Social exchange; Trait and impression learning; Prosocial and altruistic learning; Partner choice

**Agent goal:**

- Prediction: Predicting the reward magnitude (Q) and the proportion of the pool that each human or slot target will share (G), updated from feedback via reward and generosity prediction errors.
- Inference: Inferring each target's trait-level generosity from the ratio of points shared to the pool available, above and beyond the reward received.
- Evaluation: Evaluating which of two targets to choose by combining generosity x displayed pool with cached reward value (EV = w GV + (1 - w) Q), and rating each human target as a partner for a non-economic cooperative task.

**Partner type:** artificial (Four 'previous Player A participants' shown as photographs of white male faces; their sharing behaviour was generated from preset generosity and reward means plus noise, and all participants were assigned to the Player B role through a rigged drawing. Four slot machines were the non-social comparison targets.)

**Setting:** lab

**Stimuli:** photographs of four white male faces (ostensible prior participants), four colored schematic slot machines, numeric feedback ('shared'/'payout' out of a point pool), 7-point partner-preference ratings

### Main results and effect sizes

- Fitted weighting parameter w (0 = choice driven by reward value, 1 = by generosity) was significantly greater than 0.50, i.e. participants relied more on generosity than on experienced reward (median w = 0.70; Wilcoxon signed rank z = -2.98)
- w did not differ between training and test phases when allowed to vary (median training = 0.76, median test = 0.70; z = -0.61)
- Simulations showed reward-only choice would have earned more points (M = 3,133.10, s.d. = 19.92) than equal weighting (M = 2,753, s.d. = 54.76) or generosity-only choice (M = 2,472.90, s.d. = 38.43), so reliance on generosity was suboptimal for earnings
- Reward prediction errors correlated with BOLD in right ventral striatum (small-volume corrected, P_FWE < 0.05)
- Generosity prediction errors correlated with BOLD in right ventral striatum (whole-brain corrected, P_FWE < 0.05) and, uniquely, in left vlPFC, bilateral IPL, PCC, precuneus and right TPJ; these effects did not differ significantly between human and slot trials
- Test phase: participants were faster to choose targets higher in prior reward value (t(28.10) = -3.63) and in generosity (t(29.29) = -6.72), and more likely to choose them (reward z = 3.40; generosity z = 8.83); generosity effects were significantly stronger than reward effects, with no reward x generosity interactions
- A vmPFC ROI defined by the chosen-minus-unchosen point pool difference also tracked the chosen-minus-unchosen generosity difference (M = 22.82, s.d. = 37.88, t(29) = 3.30)
- vmPFC generosity parameter estimates correlated with the behavioral weighting parameter w (r = 0.35, one-tailed)
- Post-task non-economic partner preference was higher for generous targets (F(1,30) = 100.2, partial eta squared = 0.77) and for high prior reward targets (F(1,30) = 5.32, partial eta squared = 0.15), with the generosity effect significantly larger (F(1,30) = 38.36, partial eta squared = 0.56) and no interaction
- w predicted post-task reliance on generosity over reward (r = 0.42, two-tailed); vmPFC generosity estimates predicted the same post-task index (r = 0.52, two-tailed)
- Leave-one-subject-out cross-validated vmPFC ROI reproduced all effects (generosity difference t(29) = 3.00; vmPFC-w r = 0.35; vmPFC-post-task index r = 0.50)

**Effect sizes:**

- partial eta squared = 0.77 (post-task generosity effect); partial eta squared = 0.15 (post-task prior reward effect); partial eta squared = 0.56 (generosity vs reward contrast); r = 0.35 (vmPFC generosity beta x w, one-tailed); r = 0.42 (w x post-task generosity-minus-reward index); r = 0.52 (vmPFC generosity beta x post-task index); r = 0.50 and r = 0.35 in the leave-one-subject-out control analysis. Behavioral choice/RT and model-parameter tests are reported only as t, z and F statistics with no standardized effect size. No Cohen's d, R-squared or Bayes factor values are reported numerically (the group log Bayes factor and BMS results are in Supplementary Table 2, which is not available locally).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (four ostensible previous human participants, 'Player A'); (non-social for slot trials): world (four slot machines) [social for human trials] |
| Source content | outcome (points shared with the participant) presented jointly with the point pool available, so that outcome and pool together define generosity [social on human trials; non-social on slot trials] |
| Target type | other (the human target); (non-social): world (the slot machine) [social] |
| Target content | joint - (a) outcome (cached reward value Q of the target) and (b) state (mental state / disposition: the target's trait-level generosity G, i.e. the proportion of the pool they share) |

## Algorithmic level

**Winning model:** Hybrid reward + generosity RL: Q_t = Q_(t-1) + alpha*delta_R with delta_R = Reward_t - Q_(t-1); G_t = G_(t-1) + alpha*delta_G with delta_G = Generosity_t - G_(t-1); GV = G x Pool; EV = w*(GV) + (1-w)*Q; softmax with beta_Train (training) and beta_Test (test). 4 free parameters: alpha, w, beta_Train, beta_Test. Q initialized to 15 points, G initialized to 0.30, pool expectation initialized to 50 in training; displayed pools used at test.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / Q-learning delta-rule updating with a softmax choice rule (two parallel value streams combined by a linear weighting)

**Class:** prediction error learning with weighted value integration and value-based choice

**MB / MF / Bayesian:** MF (the authors state explicitly that a model-free algorithm was used because each trial had only one stage; 'hybrid' here denotes the combination of reward-value and generosity-value streams, not a model-based/model-free hybrid)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (single learning rate shared by reward and generosity updating; mean/median fitted value not reported in the available text); w [S] (weighting of generosity value versus cached reward value; median = 0.70 overall, 0.76 training, 0.70 test when allowed to vary); beta_Train (softmax inverse temperature, training phase; fitted value not reported); beta_Test (softmax inverse temperature, test phase; fitted value not reported). Priors: Gamma(1.2, scale = 5) on exploration parameters, Beta(1.1, 1.1) on the learning rate and on w.

**Update rule (LLM generated):**

$$
Q_t = Q_{t-1} + \alpha  \delta _R_t
$$

**Social term (LLM generated):**

```text
G_t = G_{t−1} + α δ_G_t, δ_G_t = Generosity_t − G_{t−1} (Eqs. 3-4), where 'Generosity was defined quantitatively as the proportion of available points shared (by human players) or paid out (by slot machines)', and EV = w(GV) + (1 − w)Q (Eq. 6) with w the weight on trait-based generosity value (Online Methods)
```

**Social parameter(s):** w [S]: weighting parameter indexing the degree to which choice is driven by learned trait-level generosity (w = 1) versus cached experienced reward value (w = 0). It is the paper's operationalization of trait-based versus reward-based valuation and correlated with vmPFC generosity signals and with post-task non-economic partner preference. Note that w was estimated across both human and slot-machine trials, so it is not exclusively social.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: Hybrid reward + generosity (winning) | Rescorla-Wagner/Q-learning delta rule, softmax | 4 | Laplace approximation to Bayesian model evidence; fixed-effects group log Bayes factor (Wilcoxon signed rank) and random-effects BMS (spm_BMS) |
| Model 2: Reward only (w = 0; classic Q-learning on cached reward value) | Q-learning, softmax |   | same |
| Model 3: Generosity only (w = 1) | delta-rule generosity learning, softmax |   | same |
| Model 4: Optimal choice (w = 0 in training, w = 1 in test) | constrained hybrid, softmax |   | same |
| Model 5: Reward in training, pool in test (w = 0 in training, w = 1 in test, generosity learning rate fixed at 0) | constrained hybrid, softmax |   | same |
| Considered variant: separate learning rate for generosity | hybrid with 2 learning rates | 5 | reported as not a significantly better fit; rejected to stabilize parameter estimates |
| Considered variant: updating pool estimates | hybrid with learned pool expectation | 4 | reported as a worse fit despite an equivalent number of parameters |

**Comparison metric:** Laplace approximation to the Bayesian model evidence, compared with fixed-effects methods (group log Bayes factor; Wilcoxon signed rank tests because of non-Gaussian distributions) and random-effects Bayesian model selection (spm_BMS in SPM8). Numeric values are in Supplementary Table 2, which is not available locally.

**Fitting method:** individual-level-fit (maximum a posteriori estimation per participant with priors on all parameters); for fMRI regressor generation the model was additionally run forward using the group mean of the best-fitting parameters

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors derived from the fitted RL model)

**Analysis type:** both

**Contrasts:**

- Training phase, feedback onset parametrically modulated by reward prediction error: right ventral striatum (small-volume corrected within an anatomical VS mask, P_FWE < 0.05)
- Training phase, feedback onset parametrically modulated by generosity prediction error: right ventral striatum (whole-brain cluster-corrected, P_FWE < 0.05), plus left vlPFC, bilateral IPL, PCC, precuneus, right TPJ
- Conjunction of reward PE and generosity PE: ventral striatum
- Unsigned (absolute) reward prediction error: right inferior frontal gyrus, middle frontal gyrus, posterior parietal cortex
- unsigned generosity PE produced no significant positive activation
- Test phase, decision epoch parametric regressor: point pool difference (chosen - unchosen): vmPFC (whole-brain corrected)
- the resulting vmPFC ROI also tracked generosity difference (chosen - unchosen), t(29) = 3.30
- Test phase, average prior reward value (chosen and unchosen): hippocampus/parahippocampal gyrus, posterior putamen, insula
- Test phase, prior reward value difference (chosen - unchosen): no significant vmPFC ROI or whole-brain effect (null result)

**Key regions:** Reward prediction error in right ventral striatum; generosity (trait) prediction error also in right ventral striatum plus a social-impression network (left vlPFC, bilateral IPL, PCC, precuneus, right TPJ) that did not track reward prediction error; vmPFC integrates displayed point pools with learned generosity at choice. Effects did not differ significantly between human and slot targets, and no dmPFC effect was found.

### Peak coordinates (MNI)

unavailable — not in main text or supplement

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (university/community sample), right-handed (mean age 22.26 years; range and s.d. not reported)

**Sample size:** N = 31 scanned (22 female; mean age = 22.26 years); 31 included in behavioral analyses; 30 included in fMRI analyses (1 excluded for reconstruction artifacts attributed to motion); 2 further participants had partial test-phase data because of scanner gradient malfunctions (1 of 4 runs and 3 of 4 runs respectively), with all available runs analyzed

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- activity in these regions did not differ significantly by target (though it remains possible that differences could emerge using other methods)
- although model-free versus model-based processing was not the theoretical concern of this study, future work could use sequential tasks to parse model-free and model-based processes, both of which may contribute to learning
- we considered a model that included a unique learning rate for generosity, but this model did not provide a significantly better fit than using one learning rate, we therefore used one learning rate to stabilize parameter estimates
- this sample size is within the standard range for the field
- the model was run forward for each participant using the mean of the best-fitting parameters across all subjects, a process used to stabilize noisy parameter estimates
- if pool differences and generosity differences had been positively correlated, an ROI based on pool signals could provide a biased test of whether this region correlates with generosity

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- coordinates_peak - MEDIUM/LOW: no peak coordinates appear anywhere in the main text or Online Methods; the paper points to Supplementary Tables 3 and 6, which are not available locally, so the field is left as unavailable rather than blank.
- all_models_tested (n_params for Models 2-5) - LOW: the text states only that the full hybrid model had four free parameters (alpha, w, beta_Train, beta_Test) and describes Models 2-5 as constraining w; the exact parameter counts are in Supplementary Table 1, which is unavailable, so n_params is left null for those models.
- model_comparison_metric - MEDIUM: the fitting and comparison procedures are fully described, but all numeric evidence values are in Supplementary Table 2, which is unavailable.
- model_params (fitted values) - MEDIUM: only median w values are reported in the main text; no mean or median alpha, beta_Train or beta_Test values appear in the available text.
- wc_rule3 - MEDIUM: 10,000 simulations per w setting were run, but they were run with the average best-fitting parameters after fitting, to compare earnings under different strategies, not as a pre-fitting model-behavior check; scored Partial rather than Yes.
- wc_rule8 - MEDIUM: no posterior predictive check is described; validation consists of convergent multilevel regressions on the objective underlying reward and generosity values and of the model-derived w correlating with independent post-task preferences; scored Partial.
- wc_rule10 - MEDIUM: the paper carries only Nature's boilerplate note that Supplementary Information and Source Data files are available online; there is no explicit data or code availability statement, and no analysis code is mentioned as shared.
- model_mb_mf - HIGH for the MF label (stated explicitly by the authors) but flagged because the model is called 'hybrid' throughout for a different reason (two value streams), which is easy to miscode as MB/MF hybrid.
- eligibility_flag - MEDIUM: left empty because human targets are presented as real prior participants and learning is over time, but the targets' behavior was in fact computer-generated and half the trials are non-social slot machines; noted in concerns rather than flagged as ineligible.
- population_age_range - MEDIUM: only the mean age is reported; no range or s.d. is given.

---

Study ID `220ccf23f56a4a405_s1` · [Open this study on the review website](../index.html#paper/hackel2015a)
