# Xiang et al. (2012)

**Computational phenotyping of two-person interactions reveals differential neural response to depth-of-thought**

Xiang, T., Ray, D., Lohrenz, T., Dayan, P., & Montague, P. R. (2012). Computational phenotyping of two-person interactions reveals differential neural response to depth-of-thought. *PLoS Computational Biology*, *8*(12), e1002841. https://doi.org/10.1371/journal.pcbi.1002841

2012 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1002841](https://doi.org/10.1371/journal.pcbi.1002841)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Behavior in a repeated trust game separated participants into levels according to how far they modeled the partner's model of them, deeper reasoners earned more, and simple reinforcement learning failed to describe the exchange at all. The depth of reasoning was reflected in which signals the brain carried, with shallow reasoners showing striatal responses to simple errors about the partner and deeper reasoners showing temporoparietal and ventral striatal responses to errors about the partner's view of them, and the depth a person adopted also depended on who they were paired with.

**Research question (LLM generated):** Whether people differ in how many steps of reasoning about a partner they use during economic exchange, and whether those differences show up in the brain.

**Study focus (LLM generated):** Mentalizing learning / depth-of-thought in social exchange; computational theory-of-mind classification during strategic interaction

**Task description:** Pairs of subjects play a 10-round multi-round trust game. One player (investor) is endowed with \$20 each round, chooses a fraction to send to a trustee (investment is tripled), and the trustee returns a fraction. Subjects are classified by depth-of-thought (levels 0, 1, 2) based on how deeply they model their partner's strategy.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | β_i (guilt/inequality aversion), k_i (depth-of-thought level), B0_i (prior beliefs over partner type) |
| θ, social parameter | β_i |
| Y, fit to | Choice behavior (investment and return amounts across 10 rounds) |

## Computational level

**Players:** Multi-agent (dyad), asymmetric (investor–trustee); 195 dyads total across 4 groups (Impersonal, Personal, BPD trustees, BPD-control trustees)

**Agent constellation:** Dyadic-interactive (Real live pairs of human subjects (195 dyads) play a 10-round multi-round trust game in the roles of investor and trustee; both players make genuine, mutually contingent decisions (investment and repayment fractions) that affect each other's payoffs across rounds.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Strategic and recursive reasoning; Belief and knowledge inference; Reciprocity; Fairness and inequity

**Agent goal:**

- Prediction: Predicting the trustee's repayment ratio on the coming round (the first-order interpersonal prediction error is the deviation of the actual repayment from this prediction).
- Inference: Inferring the partner's private type (their guilt / inequity-aversion parameter) by Bayesian updating over the history of investments and repayments, and inferring the partner's model of oneself (the second-order error is the deviation of one's own investment from the trustee's inferred expectation of it).
- Action / policy: Choosing the fraction of the \$20 endowment to invest (or of the tripled amount to repay) from among five possible actions, on the basis of these Q-values.
- Simulation / planning: Recursively simulating the partner's play one strategic level below one's own (level 1 simulates a level-0 partner, level 2 simulates a level-1 partner) and evaluating actions over the current and next round via a Bellman-form Q-value.

**Partner type:** human (Real anonymous dyads playing live, 195 pairs across four groups (Impersonal, Personal, dyads with borderline personality disorder trustees, and matched control trustees).)

**Setting:** lab

**Stimuli:** Monetary endowments, investment/return decisions; economic exchange game interface

### Main results and effect sizes

- Main Results:
- Computational ToM model fit behavior significantly better than chance (mean max log-likelihood = −11.92 ± 0.27 vs. chance = −16.1; one-sample test P = 1.51 × 10⁻³⁵)- RL model performed poorly; optimal learning rate was degenerate (no learning, random choices)- Level 1 and level 2 investors earned significantly more than level 0 investors (Tukey HSD, P < 10⁻⁶ and P < 10⁻⁵, respectively)- Level 0 investors: robust bilateral striatal activation for 1st order interpersonal PE (right caudate: t = 4.49; left caudate: t = 3.74; right putamen: t = 4.02; left putamen: t = 4.10; whole-brain FDR P < 0.05)- Level 0 > Level 1 caudate activation for 1st order PE (t = 4.04, FWE P < 0.05 SVC)- Level 2 > Level 0 right TPJ activation for 1st order PE (t = 4.70, whole-brain FDR P < 0.05)- Level 2 investors: bilateral putamen activation for 2nd order PE (right putamen: t = 3.79; left putamen: t = 3.11; whole-brain FDR P < 0.05)- Level 2 > Level 0 ventral striatal activation for 2nd order PE (t = 3.41, FWE P < 0.05 SVC)- BPD trustee group induced significantly different (lower) depth-of-thought distribution in investors vs. anonymous healthy trustees (Fisher's exact test, p = 1.68 × 10⁻⁶)

**Effect sizes:**

- Main Results:
- Computational ToM model fit behavior significantly better than chance (mean max log-likelihood = −11.92 ± 0.27 vs. chance = −16.1; one-sample test P = 1.51 × 10⁻³⁵)- RL model performed poorly; optimal learning rate was degenerate (no learning, random choices)- Level 1 and level 2 investors earned significantly more than level 0 investors (Tukey HSD, P < 10⁻⁶ and P < 10⁻⁵, respectively)- Level 0 investors: robust bilateral striatal activation for 1st order interpersonal PE (right caudate: t = 4.49; left caudate: t = 3.74; right putamen: t = 4.02; left putamen: t = 4.10; whole-brain FDR P < 0.05)- Level 0 > Level 1 caudate activation for 1st order PE (t = 4.04, FWE P < 0.05 SVC)- Level 2 > Level 0 right TPJ activation for 1st order PE (t = 4.70, whole-brain FDR P < 0.05)- Level 2 investors: bilateral putamen activation for 2nd order PE (right putamen: t = 3.79; left putamen: t = 3.11; whole-brain FDR P < 0.05)- Level 2 > Level 0 ventral striatal activation for 2nd order PE (t = 3.41, FWE P < 0.05 SVC)- BPD trustee group induced significantly different (lower) depth-of-thought distribution in investors vs. anonymous healthy trustees (Fisher's exact test, p = 1.68 × 10⁻⁶)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (trustee partner) [social] |
| Source content | action/policy (investment/return decisions) [social] |
| Target type | other (trustee partner) [social] |
| Target content | state (mental state; type/guilt parameter, beliefs about oneself) [social] |

## Algorithmic level

**Winning model:** Bayesian computational theory-of-mind (k-level) with inequality aversion utility (β_guilt; depth-of-thought k ∈ {0, 1, 2}; Bayesian belief updating over partner type)

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (recursive theory-of-mind)

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- β_i (guilt/inequality aversion parameter) [S] — governs sensitivity to advantageous inequity; range [0, 1)
- k_i (depth-of-thought level) [S] — discrete {0, 1, 2}; governs recursive depth of partner modeling
- B⁰_i (prior beliefs over partner type) [S] — initial probability distribution over partner's guilt parameter
- Softmax temperature (implicit in choice model — not explicitly named)  Mean fitted values: Not reported for individual parameters (classification frequencies: level 0 = 102/195; level 1 = 49/195; level 2 = 44/195 investors)

**Update rule (LLM generated):**

```text
Q^t_i(a^t_i, B^t_i) = ⟨U^t_i⟩_{B^t_i} + Σ_{a^t_j} P(a^t_j | {a^t_i, D^t}) Σ_{a^{t+1}_i} Q^{t+1}_i(a^{t+1}_i, B^{t+1}_i) P(a^{t+1}_i | {a^t_i, a^t_j, D^t}), with ⟨U^t_i⟩_{B^t_i} = Σ_{a^t_j} P(a^t_j | {a^t_i, D^t}) U_i(a^t_i, a^t_j; β_i) (Introduction, 'The computational model of behavior', Eq. 2). Belief update over the partner's type is stated only in words: 'player i maintains beliefs B^t_i, in the form of a probability distribution over the type of player j ... Bayes theorem is used to update the beliefs based on evidence' (no explicit update equation in the main text; generative model detailed in Supporting Information, not in the papers folder)
```

**Social term (LLM generated):**

$$
U_i(x_i, x_j; \alpha _i, \beta _i) = x_i - \alpha _i max(x_j - x_i, 0) - \beta _i max(x_i - x_j, 0)
$$

**Social parameter(s):** k (depth-of-thought) — the depth of recursive mentalizing about the partner; β (guilt) — inequality aversion governing social preference

**Social parameter, fitted value:** β_i (range 0–1)

**Comparison metric:** Average negative log-likelihood comparison (Table S3 referenced but actual values only partially reported in main text: ToM model mean = −11.92 ± 0.27 vs. chance = −16.1; RL model degenerate with optimal learning rate yielding random behavior)

No formal BIC/AIC/BMS reported. Model comparison was based on log-likelihood and qualitative assessment (RL model was degenerate).

**Fitting method:** Individual-level fit (maximum likelihood estimation of parameters for each dyad)

**Fitted data:** Choice behavior (investment and return amounts across 10 rounds)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** Univariate GLM (model-based — prediction errors derived from computational model used to sort trials into quintiles, then contrast analysis on beta images)

**Analysis type:** Both (whole-brain and ROI with SVC)

**Contrasts:**

- 1st order interpersonal PE: high (>60th percentile) vs. low (≤40th percentile) quintiles at repayment revelation
- 2nd order interpersonal PE: high vs. low quintiles at investment submission
- Group contrasts (ANOVA): Level 0 vs. Level 1 vs. Level 2 on 1st and 2nd order PEs

**Key regions:** VS, caudate, putamen, striatum, TPJ

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, vmPFC, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Right caudate | 8 | 12 | 0 |
| Left caudate | −12 | 12 | 4 |
| Right putamen | 24 | 4 | 0 |
| Left putamen | −24 | 4 | 4 |
| Caudate (level 0 > level 1) | 4 | 16 | 0 |
| Right TPJ (level 2 > level 0) | 52 | −48 | 28 |
| Right putamen (2nd order PE, level 2) | 24 | 8 | −4 |
| Left putamen (2nd order PE, level 2) | −20 | 8 | −4 |
| Ventral striatum (level 2 > level 0, 2nd order PE) | 12 | 8 | −12 |

## Study methodology, limitations and future directions

**Study design:** mixed (trustee type / partner group (anonymous vs personal-introduced healthy trustees vs borderline personality disorder trustees vs SES-matched controls))

**Field of study:** Neuroscience

**Method:** fMRI + behavioral

**Population:** clinical (18–64)

**Sample size:** N = 195 dyads (390 subjects total); ages 18–64 years. Four groups: Impersonal (48 pairs), Personal (54 pairs), BPD trustees (55 pairs), BPD-control (38 pairs). Neuroimaging analysis focused on investors only (n = 195 investors: level 0 = 102, level 1 = 49, level 2 = 44). Plus 38 lower-SES matched trustees.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** outcome / biomarker (The model-derived depth-of-thought classification was used to group investors for neural contrasts (differential striatal/TPJ prediction-error responses) and its distribution shifted toward lower levels when healthy investors played borderline (or lower-SES) trustees versus anonymous healthy trustees.)

**Code / repository:** not reported

**Limitations (from the paper):**

None recorded.

**Future directions (from the paper):**

- Further developments of this approach also incorporating genetic data promise to help uncover the genetic underpinnings of social heterogeneity.
- The neural response categories identified by this computational characterization of theory-of-mind may yield objective biomarkers useful in the identification and characterization of pathologies that perturb the capacity to model and interact with other humans.
- The space of such models is vast, and explicit choices must be made at many steps.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `model_params`: Prior beliefs B⁰ and softmax temperature not detailed in main text (MEDIUM)
- `all_models_tested`: RL model details only in Text S1, not accessible (MEDIUM)
- `model_comparison_metric`: No formal information criterion used (HIGH — directly stated)
- `effect_size`: No standardized effect sizes beyond t-values (MEDIUM)

---

Study ID `a71954caf3dc912b6_s1` · [Open this study on the review website](../index.html#paper/xiang2012a)
