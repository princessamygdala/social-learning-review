# Lamba et al. (2024)

**Keeping an eye out for change: Anxiety disrupts adaptive resolution of policy uncertainty**

Lamba, A., Frank, M. J., & FeldmanHall, O. (2024). Keeping an eye out for change: Anxiety disrupts adaptive resolution of policy uncertainty. Biological Psychiatry: Cognitive Neuroscience and Neuroimaging, 9(11), 1188-1198. https://doi.org/10.1016/j.bpsc.2024.07.015

2024 · peer-reviewed journal · [DOI: 10.1016/j.bpsc.2024.07.015](https://doi.org/10.1016/j.bpsc.2024.07.015)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), eye tracking, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How do learners trade off resolving policy uncertainty and epistemic uncertainty to learn which partners can be trusted in a dynamic trust game, and whether anxiety disrupts this flexible switching.

**Study focus (LLM generated):** Trust learning about partners' trustworthiness in a dynamic (drifting/reversing) iterated trust game, with a focus on how learners trade off resolving policy uncertainty (what to do) versus epistemic uncertainty (how much will be returned), and how trait/generalized anxiety alters that trade-off

**Task description:** Participants played 96 trials of a dynamic trust game with 3 ostensible online partners, investing \$1 or \$10 on each trial; the investment was quadrupled and the partner returned 0-50% of it, with return rates drifting slowly and reversing across the task so that the optimal policy had to be continually revised. Before seeing the outcome, participants used gaze-contingent eye movements along a prediction bar to indicate how much they expected to be returned, yielding trial-level gaze estimates of policy uncertainty (entropy across the outcome boundary) and epistemic uncertainty (dispersion of gaze), with pupil diameter recorded at feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; partner's trial-by-trial reciprocation (proportion of the quadrupled investment returned) |
| Target (learns about) | other; partner's trustworthiness (posterior belief over return rate) and, secondarily, one's own optimal investment policy |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | ζ (inverse temperature), ψ (investment bias), gamma_0pos, gamma_0neg (valence-specific decay intercepts), gamma_1pos, gamma_1neg (valence-specific decay slopes on change in policy uncertainty) |
| Y, fit to | choice behavior (\$1 vs \$10 investment decisions) |

## Computational level

**Players:** Single agent (participant), multi-target (3 preprogrammed partners: trustworthy-start, untrustworthy-start, neutral-start), non-interactive partners

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Uncertainty and change; Trust and trustworthiness; Reciprocity; Uncertainty and change

**Agent goal:**

- Prediction: Predicting, before feedback, how much of the quadrupled investment the current partner will return (indicated by gaze on a prediction bar; also the model's posterior expectation).
- Inference: Inferring each partner's trustworthiness, i.e. the posterior belief over their return rate and whether it currently lies above or below the 25% outcome boundary, as partners drift and reverse.
- Action / policy: Selecting the investment policy (invest \$10 vs \$1) with each partner and revising it when the partner's return rate crosses the outcome boundary; policy uncertainty is the entropy over these two choice probabilities.

**Partner type:** artificial (Three preprogrammed partners (usernames AmLa55, KeJo93, JaSo47 with colored avatars) whose return rates followed fixed drifting/reversing trajectories; participants were told they were playing with online partners in real time. About 68% reported some suspicion at debrief; suspicion did not predict behavior.)

**Setting:** lab

**Stimuli:** Colored avatars with usernames (AmLa55, KeJo93, JaSo47), \$1/\$10 choice boxes, a horizontal monetary prediction bar with gaze-contingent blue dot, numeric monetary feedback

### Main results and effect sizes

- Policy uncertainty from gaze (H-gaze) was greater on trials with suboptimal investments than optimal investments (t = 28.05); epistemic uncertainty from gaze (EU-gaze) was greater on optimal-response trials (t = 7.07). Only t statistics reported.
- H-gaze was greater on adjust-policy trials (t = 4.47) while EU-gaze was greater on exploit-policy trials (t = -2.89); uncertainty type x trial type interaction t = 4.82. Only t statistics reported.
- Both uncertainty types were greater when partners were untrustworthy (H-gaze t = 12.94; EU-gaze t = 8.44). Only t statistics reported.
- Model-free gaze signatures recapitulated these effects: boundary-crossing switches increased on adjust-policy trials (t = 5.57) and with untrustworthy partners (t = 9.50); sampling rate was higher on exploit than adjust trials (t = -2.14). Only t statistics reported.
- The high-anxiety group invested more money with untrustworthy partners (valence x group interactions: untrustworthy-start partner t = 2.21; neutral-start t = 2.18; trustworthy-start t = 2.05) and earned less (valence x group t = -2.51). Only t statistics reported.
- High-anxiety participants held more optimistic gaze-derived predictions of partner returns, especially with untrustworthy partners (valence x group t = 3.16). Only t statistics reported.
- The relative uncertainty index (epsilon-gaze = H-gaze - EU-gaze) shifted with partner valence in the low-anxiety group but not the high-anxiety group (valence x group t = -2.16); high-anxiety participants expressed less policy uncertainty overall (valence x group t = -2.38), with no group difference in EU. Only t statistics reported.
- Pupil-linked arousal at feedback increased on adjust-policy trials in the low-anxiety group but was suppressed in the high-anxiety group (trial type x anxiety interaction t = -3.13); low anxiety showed higher arousal with increasingly untrustworthy partners (policy period x valence t = 2.24) whereas high anxiety showed reduced arousal on loss trials (main effect of valence t = -2.52). Only t statistics reported.
- The DBRL-2 model won model comparison (protected exceedance probability > 0.99; mean AIC DBRL-2 = -56.03 low anxiety / -52.65 high anxiety, best of 4 models).
- Model-derived policy uncertainty (H) correlated with gaze-derived H (t = 2.69, beta = 0.036).
- Model-estimated H was higher on adjust than exploit trials (t = 4.94) and showed a valence x anxiety group interaction (t = 6.28), with lower policy uncertainty on loss trials in the high-anxiety group. Only t statistics reported.
- The baseline decay intercept gamma_0 differed across anxiety groups in the loss domain (valence x anxiety group interaction t = -2.33), indicating disproportionate encoding of reward history and selective forgetting of loss history in the high-anxiety group. Only t statistics reported.
- Supplement, continuous anxiety composite: predicted investments (composite x valence t = -3.79), gaze-derived predictions (t = -3.47) and the loss decay intercept gamma_0neg (t = -2.13); gaze and pupillometry measures did not reach significance with the continuous score.
- Supplement, discriminant checks: composite anxiety correlated with CES-D (r = .84) and STAI-State (r = 0.78); social anxiety (SIAS) did not survive when competing with composite anxiety (composite x valence t = -2.89).

**Effect sizes:**

- beta = 0.036 (model-derived H predicting gaze-derived H-gaze); r = .84 (composite anxiety with CES-D); r = 0.78 (composite anxiety with STAI-State); protected exceedance probability > 0.99 for DBRL-2; mean AIC per model reported in supplementary Table S2 (BRL -62.23/-56.98; DBRL-1 -60.49/-56.55; DBRL-2 -56.03/-52.65; DBRL-phi -60.64/-57.22, low/high anxiety). All other behavioral, gaze, pupillometry and model-parameter results are reported as t statistics from mixed-effects models with no standardized effect size.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (each of 3 preprogrammed 'online' partners) [social] |
| Source content | outcome (amount of the quadrupled investment the partner returns; note the realized monetary amount is jointly determined by the participant's \$1/\$10 investment and the partner's return proportion, but the learned signal is the partner's return rate) [social] |
| Target type | other (partner) [social] |
| Target content | state (mental state/trait; partner's trustworthiness, represented as a posterior belief distribution over return rate) and outcome (expected monetary return on the next trial) [social] |

## Algorithmic level

**Winning model:** DBRL-2: dynamic Bayesian RL with valence-specific decay of prior beliefs modulated by change in policy uncertainty (zeta, psi, gamma_0pos, gamma_0neg, gamma_1pos, gamma_1neg; 6 params)

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating (Bayesian reinforcement learning over a posterior distribution of partner return rates, with entropy-modulated decay/forgetting of the prior and softmax choice)

**Class:** belief updating with uncertainty-gated forgetting; uncertainty-driven regulation of the effective learning rate, feeding value-based action selection

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- zeta - inverse temperature, degree to which the learned decision rule is exploited (bounds 1 to 20); psi - investment bias / benchmark for choosing \$10 over \$1 (bounds 0.1 to 1.0); gamma_0pos [S] - positive decay intercept, degree of decay of prior beliefs following positive (rewarding) partner outcomes (bounds 0.1 to 1.0); gamma_0neg [S] - negative decay intercept, degree of decay of prior beliefs following negative (loss) partner outcomes (bounds 0.1 to 1.0); gamma_1pos [S] - extent to which positive outcomes are decayed as a function of trial-to-trial change in policy uncertainty, delta-H (bounds -2.0 to 2); gamma_1neg [S] - same for negative outcomes (bounds -2.0 to 2). Key model equations reported: H_t = -[p1 * log2(p1) + p2 * log2(p2)] over choice probabilities of investing \$10 vs \$1; gamma_pos = gamma_0pos + gamma_1pos * delta-H; gamma_neg = gamma_0neg + gamma_1neg * delta-H. Mean fitted parameter values are NOT reported numerically in the main text or supplement (shown only graphically in Figure 4E and Figure S4).

**Update rule (LLM generated):**

$$
H_t = -[p_1 \times  log_2(p_1) + p_2 \times  log_2(p_2)]
$$

**Social term (LLM generated):**

$$
\gamma _{pos} = \gamma _{0pos} + \gamma _{1pos} \times  \Delta H
$$

**Social parameter(s):** gamma_0neg and gamma_0pos (valence-specific decay intercepts governing how quickly prior beliefs about a partner's trustworthiness are forgotten after loss vs reward outcomes) and gamma_1neg / gamma_1pos (extent to which those beliefs about the partner are decayed as policy uncertainty changes). The high-anxiety group showed a valence asymmetry: preferential preservation of reward history about partners and selective decay of loss history, producing entrenched optimistic beliefs and overinvestment with untrustworthy partners.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| BRL | Bayesian reinforcement learning (static decay) | 4 | mean AIC = -62.23 (low anxiety), -56.98 (high anxiety) |
| DBRL-1 | Dynamic Bayesian reinforcement learning, gamma_1 constrained to negative values | 6 | mean AIC = -60.49 (low), -56.55 (high) |
| DBRL-2 (winning) | Dynamic Bayesian reinforcement learning, gamma_1 constraint relaxed (may increase or decrease decay with delta-H) | 6 | mean AIC = -56.03 (low), -52.65 (high); protected exceedance probability > 0.99 |
| DBRL-phi | Dynamic Bayesian reinforcement learning with an additional phi parameter | 7 | mean AIC = -60.64 (low), -57.22 (high) |

**Comparison metric:** AIC (mean negative AIC per model per anxiety group, supplementary Table S2) plus Bayesian model selection protected exceedance probability (> 0.99 for DBRL-2)

**Fitting method:** individual-level-fit (maximum likelihood estimation; parameters optimized per participant using the fmincon gradient descent function in MATLAB with 20 starting points per model)

**Fitted data:** choice behavior (\$1 vs \$10 investment decisions)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A - no neuroimaging. Physiological contrasts instead: pupil-linked arousal at feedback on adjust-policy vs exploit-policy trials, crossed with outcome valence and anxiety group.

**Key regions:** N/A - no neuroimaging

### Peak coordinates (MNI)

N/A - no neuroimaging (behavioral, eye-tracking and pupillometry study; no MNI/Talairach coordinates exist in main text or supplement)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural + eye-tracking (Eyelink 1000, 1000 Hz gaze and pupillometry); no neuroimaging

**Population:** Healthy university undergraduates (Brown University subject pool) stratified into high vs low generalized anxiety by self-report clinical cutoffs (GAD-7 >= 10 and/or STAI-Trait >= 40); no DSM-5 diagnostic assessment, so a subclinical/analogue sample rather than a diagnosed patient sample (18-25 years; mean age 20.41 years (adults, young adult undergraduate sample))

**Sample size:** N=100 recruited (47 female, 53 male; mean age 20.41 years, ages 18-25, Brown University subject pool); 6 excluded for insufficient behavioral variability or poor gaze/pupil readout; final N=94 (low anxiety n=45, high anxiety n=49). Anxiety grouping used GAD-7 >= 10 and/or STAI-Trait >= 40 clinical cutoffs.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "a key element of our task design was evoking carefully controlled social rewards and threats through computerized agents, which were perceived as believable to varying degrees among participants... Although posttask believability ratings did not significantly predict behavior, the use of social deception remains a fundamental limitation of the current design. Future work should aim to construct computerized agents that are indistinguishable from human partners or to eliminate the use of deception"
- "Our study sample was also characterized by a high prevalence of generalized anxiety symptoms... approximately half of the participants (n = 49, ~52%) indicated symptoms above clinical significance thresholds. Although reported anxiety levels in our study are higher than those observed in a general population"
- "the combined effects of an age-skewed sample and academic stress may explain higher reported anxiety levels in our study"
- "it is worth noting that exceeding cutoffs on the GAD-7 or STAI-Trait scale is not necessarily diagnostic of pathological anxiety. This highlights the need for increased clinical translation work and methodological innovation"
- "assessed anxiety levels in our study did not evaluate whether participants met the criteria for a DSM-5 generalized anxiety disorder"
- "our findings leave open the possibility that the balance between prioritizing distinct uncertainty signals may be reconfigured in anxiety disorders such that one source of uncertainty can be overly prioritized in the system"
- supplement: "Due to the constraints of collecting additional eye-tracking measures, our sample size was on the lower end (N = 94) of the power needed to detect individual differences along continuous trait dimensions"
- supplement: "there was not enough unique variance between generalized anxiety, depression, and state anxiety to individually estimate their effect on investments"

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- ["model_params - MEDIUM: parameter names, descriptions and bounds are given explicitly in supplementary Table S3 (HIGH), but mean fitted values are never reported numerically anywhere; they appear only in Figures 4E and S4. Reported bounds only.", "all_models_tested - MEDIUM: model names and parameter counts come from supplementary Table S1, whose layout is badly mangled in the .txt extraction (parameter columns rendered as loose 'x' marks). Parameter counts (4/6/6/7) and AIC values were cross-checked against Table S2 and the main text, but the exact parameter membership of DBRL-1 vs DBRL-phi is inferred from the column ordering, not directly readable.", "model_mb_mf - MEDIUM: coded 'Bayesian'. The model is a Bayesian learner over partner return rates with a softmax policy; the authors call it Bayesian reinforcement learning. It is not framed as model-based vs model-free by the authors.", "effect_size - HIGH that the paper reports almost exclusively t statistics; MEDIUM that no additional standardized effect sizes exist elsewhere (figures may contain some, but none appear in the extracted text).", "learning_mode_description target content - MEDIUM: the model's posterior is over the partner's return rate, which is simultaneously an outcome expectation and a trustworthiness inference. The authors use both framings ('beliefs about a partner's trustworthiness', 'optimistic beliefs that partners would return a greater sum'), so both are recorded.", "wc_rule3 - MEDIUM: scored Partial because simulation is thorough but explicitly post-fit. A stricter reading of 'simulate before fitting' would score No.", "eligibility_flag - HIGH: the automated-agent flag is directly supported ('In actuality, partners were programmed agents set to return predetermined reward rates').", "population_age_range - MEDIUM: the discussion states 'ages 18-25, mean age: 20.4 years'; the Methods report only mean age = 20.41 years for the recruited N=100."]

---

Study ID `1b6e9ab0e372729e7_s1` · [Open this study on the review website](../index.html#paper/lamba2024a)
