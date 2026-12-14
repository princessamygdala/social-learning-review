# Reiter et al. (2021)

**Preference uncertainty accounts for developmental effects on susceptibility to peer influence in adolescence**

Reiter, A. M. F., Moutoussis, M., Vanes, L., Kievit, R., Bullmore, E. T., Goodyer, I. M., Fonagy, P., Jones, P. B., NSPN Consortium, & Dolan, R. J. (2021). Preference uncertainty accounts for developmental effects on susceptibility to peer influence in adolescence. *Nature Communications*, 12, 3823. https://doi.org/10.1038/s41467-021-23671-2

2021 · peer-reviewed journal · [DOI: 10.1038/s41467-021-23671-2](https://doi.org/10.1038/s41467-021-23671-2) · [code/repository](https://osf.io/cf59r/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, behavioral, Adolescents, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Adolescents shifted their own patience toward that of a peer more than older participants did, and this difference was accounted for by how uncertain they were about their own preferences, with both quantities falling together within individuals across follow-up. Being swayed by others is better understood as a rational response to not yet knowing what one wants than as a specifically adolescent weakness, and higher baseline susceptibility was followed by improvement in peer relationships.

**Research question (LLM generated):** Why susceptibility to peer influence declines through adolescence.

**Study focus (LLM generated):** Social influence learning; how preference uncertainty drives susceptibility to peer influence in adolescent delay discounting

**Task description:** Participants completed a social delay discounting task in three phases: (1) they made 60 delay discounting choices expressing their own temporal preferences; (2) they made choices on behalf of another person to learn that person's discounting preferences with feedback; (3) they repeated phase 1 self-choices, allowing measurement of preference shift toward the other's discounting rate.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (experimental partner); other's delay discounting choice preferences |
| Target (learns about) | Self; own delay discounting preference (own preference uncertainty) |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | log k (discount rate), σ^2 (preference uncertainty), σ^2_other (relevance of the other), plus two further parameters not named in this paper (specified in Moutoussis et al. 2016) |
| θ, social parameter | σ² |
| Y, fit to | choice behavior (delay discounting choices across phases 1–3) |

## Computational level

**Players:** Single agent (participant), dyadic (computerized partner with manipulated delay discounting preferences)

**Agent constellation:** Dyadic-observation (Participant learns about one computerized partner's fixed delay-discounting preferences through feedback across trials; the partner does not reciprocally respond to the participant's own choices, so this is passive dyadic observation/learning about a single other, not a live two-way exchange.)

**Topic (LLM generated):** Norms, conformity and collective influence; Mentalizing and social inference; Learning strategies, modalities and selection; Conformity and majority influence; Preference learning; Confidence and information weighting [medium confidence]

**Agent goal:**

- Prediction: Predicting, in phase 2, which of the smaller-immediate or larger-delayed option the other agent would choose, with trial-by-trial feedback until an accuracy criterion is reached.
- Inference: Inferring the other agent's delay-discounting preference (their log k) from that choice feedback.
- Evaluation: Re-evaluating one's own intertemporal preferences in phase 3; the Bayesian model treats this as updating an uncertain own-preference distribution, with the preference-uncertainty parameter governing how far the participant's log k shifts toward the partner's.

**Partner type:** artificial (The paper states in its limitations that social influence was implemented by a computerized agent rather than a real interaction partner; the agent's delay-discounting preferences were experimentally set.)

**Setting:** lab

**Stimuli:** Monetary choice options (smaller-sooner vs. larger-later amounts), feedback on other's preferences (correct/incorrect)

### Main results and effect sizes

- Social susceptibility (preference shift) decreased with age cross-sectionally (r = −0.10, df = 782, t = −2.94, p = 0.003)
- Social susceptibility decreased longitudinally within-person over ~1.5-year follow-up (F(1,566.64) = 5.11, unstandardized estimate = 0.17, p = 0.02)
- Social susceptibility at baseline predicted improvement in peer relations at follow-up (z = 2.12, standardized β = 0.08, p = 0.03), driven by younger (<18) subsample (z = 2.17, standardized β = 0.20, p = 0.03)
- Preference uncertainty negatively correlated with age at baseline (r = −0.15, t = −4.36, df = 780, p < 0.001)
- Preference uncertainty decreased longitudinally (F(1,564.86) = 5.69, p = 0.02) with age × time interaction (F(1,565.41) = 9.29, p = 0.002)
- Full mediation: age effect on social susceptibility mediated by preference uncertainty (proportion of mediation z = 3.03, standardized β = 0.723, p = 0.002)
- Longitudinal change in preference uncertainty covaried with change in social susceptibility (z = 3.82, standardized β = 0.205, p < 0.001)
- Baseline mPFC myelin (MT) predicted longitudinal decrease in preference uncertainty (z = −2.14, standardized β = −0.13, p = 0.03)

**Effect sizes:**

- Cross-sectional age–susceptibility: r = −0.10
- Cross-sectional age–preference uncertainty: r = −0.15
- Mediation proportion: standardized β = 0.723
- Longitudinal change covariation (preference uncertainty × social susceptibility): standardized β = 0.205
- mPFC myelin → preference uncertainty change: standardized β = −0.13
- Social susceptibility → peer relations change (younger group): standardized β = 0.20

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (experimental partner/computerized agent) [social] |
| Source content | action/policy (other's delay discounting choices and preferences) [social] |
| Target type | self [non-social] |
| Target content | state (own preference/taste — delay discounting rate) [non-social] |

## Algorithmic level

**Winning model:** Bayesian belief updating model of preference uncertainty (5 parameters: log k, σ² [preference uncertainty], σ²_other [relevance of other], noise parameters). Previously validated in Moutoussis et al. (2016).

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating (informational conformity)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- log k: log hyperbolic discounting parameter (discount rate); mean fitted values reported as distributions, not single values
- σ² (preference uncertainty) [S]: width of belief distribution over own discounting preference — captures how uncertain a person is about their own preferences prior to social exposure; key developmental parameter
- σ²_other (relevance of the other) [S]: width of reference distribution assumed shared by subject and social partner — captures how relevant the other's preferences are
- Additional noise/choice parameters (exact specification deferred to Moutoussis et al., 2016)

**Social term (LLM generated):**

```text
'The model further assumes that both the subject and the social partner come from the same reference distribution N(k; σ²), the width of which describes the ‘relevance of the other’ and is a fitted parameter of the model. By observing the preference choice data of the other, d_O, subjects can update their own preference belief distribution p(k)' (Methods, 'Computational modelling', p. 10; the only equation printed is the hyperbolic discount V_D = R_D/(1 + kD), Eq. 1)
```

**Social parameter(s):** σ² (preference uncertainty) [S] — degree of uncertainty about one's own delay discounting preferences; higher uncertainty leads to greater adoption of others' preferences (informational conformity mechanism). σ²_other (relevance of the other) [S] — captures the assumed similarity between subject and social partner, determining how much the other's preferences influence belief updating.

**Social parameter, fitted value:** σ²

### Model comparison

- [{"name": "Bayesian preference uncertainty model", "family": "Bayesian belief updating", "n_params": 5, "metric": "model selection in prior validation study (Moutoussis et al., 2016)"}]
- Note: The present paper does not perform new model comparison
- the model was validated and selected in a prior study (Moutoussis et al., 2016) on 738 of the 784 baseline participants. The prior study tested this model against alternatives including softmax decision noise.

**Comparison metric:** Model selection performed in prior validation study (Moutoussis et al., 2016); deviance-based fit measure used in current study as covariate. No new model comparison in this paper.

**Fitting method:** individual-level-fit (sampling-based Bayesian fitting, as noted by deviance measure "appropriate for sampling-method based fits")

**Fitted data:** choice behavior (delay discounting choices across phases 1–3)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (structural MRI — quantitative magnetization transfer mapping for myelin estimation; no functional imaging)

**Analysis type:** ROI

**Contrasts:**

- N/A (no functional neuroimaging contrasts
- structural ROI analysis only)

**Key regions:** mPFC, AI

### Peak coordinates (MNI)

unavailable — not in main text or supplement. Anatomically defined ROI masks used (Harvard-Oxford atlas, mPFC thresholded at 30%; angular gyrus control ROI).

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Neuroscience

**Method:** behavioral, structural MRI (magnetization transfer mapping)

**Population:** adolescents

**Sample size:** N = 784 (401 female) at baseline, ages 14.10–24.99 (mean = 19.05, sd = 2.96); N = 569 (284 female) at ~1.5-year follow-up; N = 55 retest subsample (3 time points including 6-month short follow-up); N = 186 (91 female) with structural MRI at both time points. N = 738 of baseline previously used in Moutoussis et al. (2016) model validation.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Preference uncertainty decreased cross-sectionally and longitudinally with age and statistically mediated (full mediation) the developmental decrease in social susceptibility; baseline mPFC myelin marker predicted longitudinal decline in preference uncertainty.)

**Code / repository:** [https://osf.io/cf59r/](https://osf.io/cf59r/)

**Limitations (from the paper):**

- Further limitations of this study relate to ecological validity, in that a social influence was implemented by a computerised agent rather than a real social interaction partner"
- "The study did not include a non-social control condition"
- "a limitation is that model fit correlated with age, such that younger participants were fit less well by our computational model"
- "Varying goodness-of-fit of a specific model is a challenge for developmental modelling studies and may be indicative of either varying stochasticity or different cognitive processes underlying task behaviour at different ages"
- "the effect size of the developmental effects on susceptibility to social influence, as well as their association with peer relations or neuro-developmental markers, was lower than might be expected from theoretical accounts and lower sample size studies"
- "our sample did not include very young adolescents for whom strong susceptibility effects have been reported previously

**Future directions (from the paper):**

- Future studies of adolescent development might usefully manipulate both informational and normative sources of conformity to disentangle their respective effects on adolescent behavior, as well as test for potential interactions between these processes.
- Further research could assess whether the extent to which susceptibility is adaptive depends on the type of environment an adolescent grows up in.
- Varying goodness-of-fit of a specific model is a challenge for developmental modeling studies... Potential solutions are now emerging in the literature, including novel data analysis strategies or experimental design specifically tailored to disentangle random from directed choices across development.
- Further limitations of this study relate to ecological validity, in that a social influence was implemented by a computerized agent rather than a real social interaction partner
- the study did not include a non-social control condition.
- It highlights the need for larger sample sizes and replication in order to estimate meaningful effect sizes in the field of developmental psychology.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- all_models_tested: MEDIUM — no new model comparison in this paper; relies on Moutoussis et al. (2016) validation
- model_params: MEDIUM — full parameter specification deferred to Moutoussis et al. (2016); 5 parameters mentioned but not all named explicitly in this paper
- coordinates_peak: LOW — no peak coordinates reported; anatomically defined ROI masks used
- wc_guidelines rules 2, 3, 7: MEDIUM — model comparison and simulation were performed in prior study, not this one

---

Study ID `a7a46fe1cb9c1429d_s1` · [Open this study on the review website](../index.html#paper/reiter2021a)
