# Moutoussis et al. (2024)

**Impressions about harm are formed rapidly and then refined, modulated by serotonin**

Moutoussis, M., Barnby, J., Durand, A., Croal, M., Dilley, L., Rutledge, R. B., & Mason, L. (2024). Impressions about harm are formed rapidly and then refined, modulated by serotonin. *Social Cognitive and Affective Neuroscience*, *19*(1), nsae078. https://doi.org/10.1093/scan/nsae078

2024 · peer-reviewed journal · [DOI: 10.1093/scan/nsae078](https://doi.org/10.1093/scan/nsae078) · [code/repository](https://github.com/mmoutou/Classify-refine_Sharing_)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: preregistered, code available, pharmacological, Healthy adults, Pharmacology, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Attributions about another's motives appear to be made in two stages, an early commitment to a broad category followed by gradual refinement within it, rather than by smooth accumulation of evidence. The serotonergic manipulation left judgments of malice largely unchanged while making people less certain in their initial categorization, which is a modest effect on the confidence of the attribution rather than on its content.

**Research question (LLM generated):** How people decide whether someone treating them unfairly is being malicious or merely self-interested, and whether serotonin alters that judgment.

**Study focus (LLM generated):** Mentalizing learning / harm attribution learning — how individuals learn to classify and refine attributions of harmful intent vs. self-interest in others' economic decisions, and the modulatory role of serotonin (citalopram).

**Task description:** In a modified repeated Dictator Game ("Sharing Game"), participants (receivers) observe four on-screen dictators each making 12 fair (5:5) or unfair (10:0) splits. After each split, participants rate the dictator's likely harmful intent and self-interest, and before each split they report their expectation of a fair outcome.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (dictator); observed fair/unfair split decisions (action/policy) |
| Target (learns about) | Other (dictator); harmful intent vs. self-interest motives (mental states) |
| f, model | hidden Markov or change-point model |
| θ, parameters | pHI0, pSI0, dEv, αPrec, wH, wS, w0, λ_other, aEv, ω |
| θ, social parameter | pHI0 |
| Y, fit to | choice behavior (fairness expectations, harm intent ratings, self-interest ratings) |

## Computational level

**Players:** Single agent (participant as receiver), multi-target (4 dictators; 2 mostly fair, 2 mostly unfair)

**Agent constellation:** Dyadic-observation [medium confidence] (Participants (as receivers) view 4 distinct on-screen dictators (2 mostly fair, 2 mostly unfair), each encountered for 12 consecutive trials in a block (sequential blocks, not simultaneous exposure), rating harm-intent/self-interest attributions after each split. There is no live exchange back from any dictator (fixed/simulated splits) and no explicit network/hierarchy structure; closest to Group given that multiple (4) distinct others are tracked and individually modeled, though the blocked (one-dictator-at-a-time) structure is a judgment call versus a strict Dyadic-observation x4 reading.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Groups, identity and social structure; Modulators and contexts of learning; Intention and goal inference; Trait and impression learning; Fairness and inequity; Prejudice and intergroup bias; Pharmacological intervention

**Agent goal:**

- Prediction: Reporting, before each split, the expected probability that this dictator will split the coins fairly.
- Inference: Inferring the dictator's latent motives along two dimensions, intent to harm and self-interest, from the observed sequence of fair and unfair splits.

**Partner type:** artificial (Four on-screen 'dictators' portrayed by licensed stock photographs of women varying in age and ethnicity; split sequences were experimenter-programmed (2 dictators 80% fair, 2 dictators 20% fair) with fictive money.)

**Setting:** lab

**Stimuli:** Photos of women of varying age and ethnicity (black vs. white), monetary split outcomes (fair 5:5 vs. unfair 10:0)

**Keywords:** computational neuroscience, attribution, racial bias, serotonin

### Main results and effect sizes

- Main Results:
- Classify-refine model superior to classic learning model (median BIC 372.21 vs. 446.69, Wilcoxon P < 1E-5)
- Model without POC bias preferred over model with POC bias (median BIC 366.2 vs. 372.2, Wilcoxon P = 8.5E-4); only 10/73 participants better fit by bias model
- Average HI attributions increased with subjective SES (β = 0.109, SE = 0.048, P = .030)
- Citalopram did not significantly affect HI attributions (P = .11)
- Modest evidence citalopram enhanced SI attributions (β = 0.269, SE = 0.134, P = .048)
- Citalopram decreased typing confidence parameter aEv (β = −1.18, SE = 0.50, P = .023)
- initHarmInt stability baseline-to-followup (P = .0096, adj. R² = 0.096)
- typingConf stability (P = .00011, adj. R² = 0.21)
- fairnessB stability (P = 1.5E-5, adj. R² = 0.253)

**Effect sizes:**

- Main Results:
- Classify-refine model superior to classic learning model (median BIC 372.21 vs. 446.69, Wilcoxon P < 1E-5)
- Model without POC bias preferred over model with POC bias (median BIC 366.2 vs. 372.2, Wilcoxon P = 8.5E-4); only 10/73 participants better fit by bias model
- Average HI attributions increased with subjective SES (β = 0.109, SE = 0.048, P = .030)
- Citalopram did not significantly affect HI attributions (P = .11)
- Modest evidence citalopram enhanced SI attributions (β = 0.269, SE = 0.134, P = .048)
- Citalopram decreased typing confidence parameter aEv (β = −1.18, SE = 0.50, P = .023)
- initHarmInt stability baseline-to-followup (P = .0096, adj. R² = 0.096)
- typingConf stability (P = .00011, adj. R² = 0.21)
- fairnessB stability (P = 1.5E-5, adj. R² = 0.253)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (dictator partner) [social] |
| Source content | action/policy (fair vs. unfair economic split decisions) [social] |
| Target type | other (dictator partner) [social] |
| Target content | state (mental state; harmful intent vs. self-interest motives) [social] |

## Algorithmic level

**Winning model:** Classify-refine active inference HMM (2-state per attribution dimension; 10 params: pHI0, pSI0, dEv, αPrec, wH, wS, w0, λ_other, aEv, ω) — no POC bias, no evidence ratio parameter

**Family:** hidden Markov or change-point model

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (classify-refine mentalizing)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- pHI0 (initHarmInt): Central tendency of initial/prior beliefs over harm intent attribution [S]
- pSI0 (initSelfInt): Central tendency of initial/prior beliefs over self-interest attribution [S]
- dEv (IntentAttrEv): Certainty of prior belief in positive or negative intent attribution
- αPrec (decisPrec): Baseline decision precision / inverse temperature
- wH (wHarmInt): Weight of harm intent in dictator's policy fairness [S]
- wS (wSelfInt): Weight of self-interest in dictator's policy fairness [S]
- w0 (fairnessB): Bias (intercept) in dictator's policy fairness function
- λ_other: Learning rate from one dictator to the next [S]
- aEv (typingConf): Confidence/certainty of prior belief over typing the level of niceness of "positive" and "negative" character classes [S]
- ω (learnRetn): Extent of learning retention from trial to trial  Excluded parameters in winning model:
- evidRatio (EvRat): Ratio of initial evidence over HI vs. SI — excluded (ratio = 1)
- POCbias: Bias for non-white dictators — excluded (bias = 0)  Mean fitted values: Not reported in main text.

**Update rule (LLM generated):**

$$
a_t = \omega  a_{t-1} + o_t  s_t
$$

**Social term (LLM generated):**

```text
π_fair(HI_j, SI_k) = invlogit((1/2 − HI_j) wH + (1/2 − SI_k) wS − w0) (Supplementary Eq. S1; main-text Eq. 1): the dictator's harm intent and self-interest map to the probability of a fair split; partner-to-partner learning δpHI = d_HI · g − pHI0 (ditto for δpSI), pHI0 ← pHI0 + λ_other δpHI, dEv ← dEv + λ_other, aEv ← aEv + λ_other (Supplementary Eq. S6)
```

**Social parameter(s):** pHI0 (initial harm intent prior), pSI0 (initial self-interest prior), wH (weight of harm intent on fairness), wS (weight of self-interest on fairness), λ_other (cross-dictator learning rate), aEv (typing confidence — how quickly one classifies others as beneficial vs. detrimental)

**Social parameter, fitted value:** pHI0

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Classic learning model (6-bin HMM) | Active inference / HMM | ~10-12 | BIC |
| Classify-refine model (full, with POC bias + evidence ratio) | Active inference / HMM | 12 | BIC |
| Classify-refine model (no POC bias, with evidence ratio) | Active inference / HMM | 11 | BIC |
| Classify-refine model (no POC bias, no evidence ratio) — WINNING | Active inference / HMM | 10 | BIC |
| Classify-refine model (with POC bias, no evidence ratio) | Active inference / HMM | 11 | BIC |

**Comparison metric:** BIC (corrected for small samples), AIC

**Fitting method:** individual-level-fit (MAP estimation with weakly informative priors, adaptive grid-search optimization with multiple initial conditions)

**Fitted data:** choice behavior (fairness expectations, harm intent ratings, self-interest ratings)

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
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A — no neuroimaging

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (citalopram 20 mg vs placebo (randomized, placebo-controlled) plus dictator ethnicity (black vs white photos) in a repeated Dictator/Sharing Game task)

**Intervention:** subchronic (week-long) SSRI (citalopram) pharmacological intervention

**Field of study:** Pharmacology, Psychiatry / Computational psychiatry

**Method:** behavioral (with pharmacological manipulation: citalopram vs. placebo, week-long)

**Population:** healthy adults

**Sample size:** N = 74 enrolled (44 female, 29 male, 1 missing); 42 randomized to citalopram, 32 to placebo; 73 completed baseline, 66 completed follow-up. Young adult sample (median age = 25), highly educated, low income, predominantly BAME backgrounds (most common ethnicities: white and Chinese).

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (referenced as preregistered predictions; OSF preregistration: https://doi.org/10.17605/OSF.IO/HT95F)

**Role of modeling:** outcome / biomarker (Citalopram vs placebo decreased typing confidence aEv (wave x drug interaction, interpreted as enhanced belief refinement) and modestly increased initSelfInt pSI0 but did not raise pHI0; the ethnicity-bias parameter did not improve model fit and was excluded (race manipulation largely null).)

**Code / repository:** [https://github.com/mmoutou/Classify-refine_Sharing_](https://github.com/mmoutou/Classify-refine_Sharing_)

**Limitations (from the paper):**

- Study did not involve participants with clinically significant symptoms
- citalopram had no effect on mood and anxiety measures
- absence of detectable biases related to low subjective socioeconomic status or ethnicity needs replication in samples more representative of the general population
- mechanisms of serotonergic antidepressant action need to be studied over longer time spans.

**Future directions (from the paper):**

- Our close replication of a robust correlation between initial beliefs in HI and SI suggests that future studies should consider their commonality (harm-benefit intent) and contrast (other-self focus).
- Future research should compare our (Bayesian) classify-refine models with associative learning employing multiple learning processes, by which the brain may approximate Bayesian inference.
- It would be important for longer, clinical studies to include social-cognitive tasks such as the one used here, since our study did not involve participants with clinically significant symptoms.
- The happy absence of detectable biases related to low subjective socioeconomic status or ethnicity needs replication in samples more representative of the general population.
- Relevant mechanisms of serotonergic antidepressant action will need to be studied over longer time spans.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | structural; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested: MEDIUM — exact number of parameters for classic model not stated in main text; detailed model equations in supplement (not accessible)
- model_params (mean fitted values): LOW — mean fitted values not reported in main text; may be in supplement
- wc_guidelines Rule 3 (simulate): MEDIUM — supplement may contain simulation details but is not accessible
- wc_guidelines Rule 5 (parameter recovery): MEDIUM — supplement may contain this but not accessible
- wc_guidelines Rule 6 (model recovery): MEDIUM — supplement may contain this but not accessible

## Task figure

![Task figure](../task_figures/ade9c058c35e6948e.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ade9c058c35e6948e_s1` · [Open this study on the review website](../index.html#paper/moutoussis2024a)
