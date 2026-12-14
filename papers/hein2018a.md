# Hein et al. (2018)

**Pain relief provided by an outgroup member enhances analgesia**

Hein, G., Engelmann, J. B., & Tobler, P. N. (2018). Pain relief provided by an outgroup member enhances analgesia. *Proceedings of the Royal Society B: Biological Sciences*, *285*(1887), 20180501. https://doi.org/10.1098/rspb.2018.0501

2018 · peer-reviewed journal · [DOI: 10.1098/rspb.2018.0501](https://doi.org/10.1098/rspb.2018.0501) · [code/repository](https://github.com/AffectiveNeuroeconomics/Social_)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Relief provided by an outgroup member produced a larger reduction in later pain than the same relief from an ingroup member, and the strength of the learned expectation of relief, tracked in anterior insula, accounted for the difference. Help that is unexpected given the social context is learned about more strongly, and that learning has consequences for bodily experience.

**Research question (LLM generated):** Whether the group membership of the person providing pain relief changes how much is learned from that relief and how much pain is subsequently felt.

**Study focus (LLM generated):** Social analgesia / pain relief learning modulated by intergroup context (ingroup vs. outgroup treatment provider)

**Task description:** Participants received painful electrical stimulation and learned to associate a cue with pain; during treatment, an ingroup or outgroup confederate ostensibly decided on 75% of trials to prevent pain, providing pain relief. Before and after treatment, participants received pain stimulation and rated pain while undergoing fMRI.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (ingroup or outgroup treatment provider); pain relief/pain delivery outcomes |
| Target (learns about) | World; anticipated pain relief value (cue-outcome association) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | none (α fixed at 0.3) |
| Y, fit to | Neural activity (parametric modulator of fMRI); behavioral emotion ratings (for learning rate confirmation) |

## Computational level

**Players:** Single agent (participant), single target (1 confederate: ingroup or outgroup treatment provider); between-subjects design (N=18 ingroup treatment, N=18 outgroup treatment)

**Agent constellation:** Dyadic-interactive [medium confidence] (A single confederate (ingroup or outgroup) provides pain relief on a fixed 75% schedule; the participant passively experiences this single other's actions with no live back-and-forth exchange.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Groups, identity and social structure; Social threat and fear; Prejudice and intergroup bias; Intergroup impression formation [medium confidence]

**Agent goal:**

- Prediction: Anticipating pain relief from the green-arrow cue during treatment, formalized as a reinforcement learning value V_t updated by relief prediction errors and used as a parametric regressor on anterior insula activity.
- Evaluation: Re-evaluating the cue from a pain predictor to a relief predictor, expressed in pre-to-post reductions in subjective pain ratings and insula pain responses.

**Partner type:** human (Four confederates, counterbalanced, served as ingroup or outgroup treatment providers and sat visibly next to the scanner; group membership was conveyed by nationality and name.)

**Setting:** lab

**Stimuli:** Visual cues (green arrow, lightning bolt symbols), painful electrical shocks, emotion rating scales

**Keywords:** reinforcement, ingroup bias, outgroup support, classical conditioning, expectation, anterior insula

### Main results and effect sizes

- Main Results:
- Pre-to-post pain rating reduction in outgroup treatment group (d = 0.74, p = 0.006) but not ingroup treatment group (d = 0.03, p = 0.87)
- Time × treatment group interaction on pain ratings (F(1,34) = 6.13, f = 0.425)
- Interaction of learning signal × social context on pre-post pain rating difference (F(1,30) = 7.421, f = 0.497)
- Right AI tracks learned pain relief anticipation across both groups (Z = 3.7, p(SV FWE) = 0.04, d(cluster) = 0.76, d(anatomical mask) = 0.318)
- Pre-vs-post reduction in bilateral AI pain response after outgroup treatment: left AI (Z = 3.68, p(SV FWE) = 0.05, d(cluster) = 0.8, d(anatomical mask) = 0.38)
- Learning signal predicts pre-post change in right AI pain-related activation (Z = 4.4, p(SV FWE) = 0.006, f²(cluster) = 0.36, f²(anatomical mask) = 0.42)
- Path analysis: indirect effect via learning significant (Path a standardized = −0.409, Path b standardized = 0.330); direct path not significant (standardized = −0.121)
- Moderated mediation by treatment group (χ²(1) = 4.56, p = 0.033, w = 0.356)
- Impression ratings: main effect of social context (F(1,34) = 10.85, f = 0.565); ingroup rated more favorably

**Effect sizes:**

- Main Results:
- Pre-to-post pain rating reduction in outgroup treatment group (d = 0.74, p = 0.006) but not ingroup treatment group (d = 0.03, p = 0.87)
- Time × treatment group interaction on pain ratings (F(1,34) = 6.13, f = 0.425)
- Interaction of learning signal × social context on pre-post pain rating difference (F(1,30) = 7.421, f = 0.497)
- Right AI tracks learned pain relief anticipation across both groups (Z = 3.7, p(SV FWE) = 0.04, d(cluster) = 0.76, d(anatomical mask) = 0.318)
- Pre-vs-post reduction in bilateral AI pain response after outgroup treatment: left AI (Z = 3.68, p(SV FWE) = 0.05, d(cluster) = 0.8, d(anatomical mask) = 0.38)
- Learning signal predicts pre-post change in right AI pain-related activation (Z = 4.4, p(SV FWE) = 0.006, f²(cluster) = 0.36, f²(anatomical mask) = 0.42)
- Path analysis: indirect effect via learning significant (Path a standardized = −0.409, Path b standardized = 0.330); direct path not significant (standardized = −0.121)
- Moderated mediation by treatment group (χ²(1) = 4.56, p = 0.033, w = 0.356)
- Impression ratings: main effect of social context (F(1,34) = 10.85, f = 0.565); ingroup rated more favorably

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (ingroup or outgroup treatment provider) [social] |
| Source content | outcome (pain relief vs. pain delivery) [non-social] |
| Target type | world (pain anticipation / cue value) [non-social] |
| Target content | state (anticipated pain relief value associated with cue) [non-social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner (fixed α = 0.3; V(t+1) = V(t) + α(λ(t) − V(t)))

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): fixed at 0.3 (behaviorally estimated: 0.35 [0.24–0.45] outgroup; 0.39 [0.28–0.49] ingroup)
- λ(t): outcome (+1 pain relief, −1 pain)
- V(t): pain relief anticipation value (used as parametric modulator)
- δ(t): prediction error = α(λ(t) − V(t))

**Update rule (LLM generated):**

$$
V_{t+1} = V_t + \delta _t with \delta _t = \alpha  (\lambda _t - V_t)
$$

**Social term (LLM generated):**

```text
No separate social term: λ_t in δ_t = α (λ_t − V_t) is the interaction partner's decision to provide pain relief (1) or pain (−1); group membership of the partner (ingroup vs outgroup treatment) enters only the second-level OLS regression y_i = β_0 + β_1 AIS_i + β_2 G_i + β_3 AIS_i G_i + β_4 X_i + ε_i (Supplement, 'Regression analyses', p. 5)
```

**Social parameter(s):** None explicitly — the social manipulation is between-subjects (ingroup vs. outgroup), not parameterized within the RL model. The model is identical across groups.

### Model comparison

- [{"name": "Rescorla-Wagner (fixed α = 0.3)", "family": "Rescorla-Wagner", "n_params": 0, "metric": "N/A — fixed parameter, no model comparison"}]
- Note: Only one model was used. The learning rate was fixed at 0.3 based on literature
- behavioral confirmation was done post hoc by fitting α to emotion ratings (mean fitted α ≈ 0.35 outgroup, 0.39 ingroup, not significantly different from 0.3).

**Comparison metric:** N/A — only one model tested; learning rate confirmed via behavioral fitting (non-linear least squares)

**Fitting method:** params-calculated-independently (fixed α = 0.3; post hoc behavioral confirmation via non-linear least squares fitting of emotion ratings)

**Fitted data:** Neural activity (parametric modulator of fMRI); behavioral emotion ratings (for learning rate confirmation)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — trial-by-trial V(t) from RL model used as parametric modulator of cue-related BOLD

**Analysis type:** both (primary analyses used ROI with bilateral anatomical insular cortex masks and SV FWE correction; exploratory whole-brain analyses also reported at p < 0.001 uncorrected, k ≥ 5)

**Contrasts:**

- Pain relief anticipation (V(t)) as parametric modulator during pain-predicting cue → right AI (SV FWE p = 0.04)
- Pre-treatment pain > post-treatment pain (outgroup group) → bilateral AI (left AI, SV FWE p = 0.05)
- Pre-vs-post pain change predicted by right AI learning signal (regression) → right AI (SV FWE p = 0.006
- whole-brain cluster FWE p = 0.02)

**Key regions:** insula, AI

**Regions, atlas parcels of the reported peaks (LLM generated):** dlPFC, insula, STS, vmPFC, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| right anterior insula/inferior frontal gyrus | 48 | 26 | 2 |
| right anterior insula/inferior frontal gyrus (sub-peak) | 39 | 26 | 5 |
| left temporal pole | −33 | 17 | −22 |
| left SMA | −15 | 5 | 62 |
| right SMA | 6 | 11 | 59 |
| right middle frontal gyrus | 42 | −4 | 53 |
| right middle occipital gyrus | 36 | −88 | 8 |
| right fusiform gyrus | 30 | −67 | −13 |
| left superior occipital gyrus | −15 | −97 | 17 |
| left middle temporal gyrus | −51 | −55 | 5 |
| left lingual gyrus | −18 | −85 | −10 |
| right lingual gyrus | 21 | −85 | −13 |
| left precentral gyrus | −45 | 2 | 29 |
| right precentral gyrus | 51 | 5 | 32 |
| cerebellar vermis | 3 | −40 | −13 |
| left anterior insula | −42 | 2 | 5 |
| left postcentral gyrus | −63 | −22 | 20 |
| left inferior parietal lobe | −51 | −25 | 41 |
| right anterior insula | 39 | 17 | −7 |
| left anterior insula/left inferior frontal gyrus | −39 | 20 | −4 |
| left inferior frontal gyrus | −57 | 14 | 5 |
| left SMA | −18 | −10 | 59 |
| right SMA | 15 | 11 | 62 |
| left middle temporal gyrus | −54 | −16 | −16 |

## Study methodology, limitations and future directions

**Study design:** experiment (group membership of the pain-relief provider (ingroup vs outgroup, between-subjects))

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=22.7)

**Sample size:** N = 40 (36 included in analyses after 4 exclusions: 2 motion artefacts, 2 technical problems); 18 ingroup treatment, 18 outgroup treatment; all male; mean age = 22.7 (SE = 0.41)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The RL-derived neural learning signal in right anterior insula mediated the effect of outgroup (vs ingroup) social prior on pre-to-post pain reduction, whereas behavioral learning rates did not differ between groups.)

**Code / repository:** [https://github.com/AffectiveNeuroeconomics/Social_](https://github.com/AffectiveNeuroeconomics/Social_)

**Limitations (from the paper):**

- The relatively small sample size (N = 40, 36 included in all analyses) remains a limitation of this study"
- "Owing to the complex experimental design (social group manipulation, pain thresholding, coordination between four confederates and the participants), it was not possible to record data from more than 40 subjects"
- authors encourage future research to adapt and simplify the design
- all-male sample acknowledged implicitly by describing design choice to "limit total number of confederates and avoid complications of gender-mixed pairing

**Future directions (from the paper):**

- That said, future research may want to assess changes in prejudices potentially arising from the treatment.
- It is possible that a personal interaction is required to unleash analgesic effects of ingroup support.
- We strongly encourage future research to focus on specific aspects of the current results and adapt the experimental design accordingly. One suggestion would be to use a simpler group intervention or perform group intervention outside the scanner.
- However, the relatively small sample size (N=40, 36 included in all analyses) remains a limitation of this study.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- `winning_model`: MEDIUM confidence — described as "standard reinforcement learning model" but with fixed (not fitted) learning rate for primary analysis
- `eligibility_flag`: MEDIUM — borderline computational modeling (fixed-parameter RL as parametric modulator)
- `social_param`: LOW — no social parameter within the model; social variable is between-subjects only
- `model_comparison_metric`: N/A — only one model, no comparison
- `effect_size`: HIGH — multiple effect sizes reported throughout (Cohen's d, f, f², w, standardized path coefficients)

---

Study ID `af87f2f9e5c91cf2a_s1` · [Open this study on the review website](../index.html#paper/hein2018a)
