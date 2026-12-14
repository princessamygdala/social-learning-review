# Hein et al. (2016)

**How learning shapes the empathic brain**

Hein, G., Engelmann, J. B., Vollberg, M. C., & Tobler, P. N. (2016). How learning shapes the empathic brain. Proceedings of the National Academy of Sciences, 113(1), 80-85. https://doi.org/10.1073/pnas.1514539112

2016 · peer-reviewed journal · [DOI: 10.1073/pnas.1514539112](https://doi.org/10.1073/pnas.1514539112)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether and how a learning intervention in which participants repeatedly receive costly help from an out-group member increases empathy-related anterior insula responses to out-group pain, and whether prediction-error signals during the intervention drive this change.

**Study focus (LLM generated):** Empathy learning in an intergroup context: whether and how the well-documented suppression of empathy-related anterior insula responses to out-group suffering can be reduced by a negative-reinforcement learning intervention in which the participant repeatedly receives costly help from a single out-group member, and whether the resulting prediction-error-driven change in positivity toward that helper generalizes to empathy for a different out-group member. The paper frames this as an 'empathy-learning model' in which empathic responses are updated by any information that elicits prediction errors about another person.

**Task description:** Forty Swiss men underwent a three-part fMRI session: a preintervention empathy session in which they watched an in-group (Swiss) and an out-group (Balkan-descent) confederate receive painful stimulation (18 trials each), a 20-trial intervention in which one named confederate could give up five Swiss francs to cancel a shock to the participant (help on 15 of 20 trials, in random order; the helper was an out-group member in the experimental group and an in-group member in the control group), and a postintervention empathy session identical to the first except that the pain was observed in a NEW in-group and a NEW out-group member. After each intervention trial the participant rated how he felt about the potential helper on an emotion rating scale.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (social); a confederate's costly helping vs. non-helping decisions and the resulting cancellation or delivery of a painful shock to the participant |
| Target (learns about) | other/group (social); the positivity (value) of an out-group helper, generalizing to empathy for a different out-group member |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | none fitted (α fixed at 0.3; λ fixed at 54 for help and 6 for no help; V_1 set to each participant's own pre-scan impression rating) |
| Y, fit to | neural activity (trial-by-trial model-derived prediction errors were used as parametric regressors against fMRI BOLD at the time the helper's decision was revealed). The model was not fit to choice behavior, because participants made no choices in the intervention. Self-report emotion ratings were used separately: as an independent parametric regressor and, per the Methods, as the basis for an additional prediction error estimate said to confirm the applied learning rate (that check is in Supporting Information, which is not available here). |

## Computational level

**Players:** Single agent (participant, passive learner) with a dyadic helper (one confederate) plus observed pain targets: one in-group and one out-group confederate before the intervention and a different (new) in-group and out-group individual after it. Participants and confederates were told they would not meet after the study and had separate displays so emotion ratings stayed anonymous.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Affective, moral and prosocial learning; Groups, identity and social structure; Empathy and vicarious experience; Social affiliation and relational value; Prejudice and intergroup bias; Group attributes and stereotypes

**Agent goal:**

- Prediction: Predicting on each intervention trial whether the named in-group or out-group helper will give up money to cancel the participant's shock; a Rescorla-Wagner value V_t seeded with the participant's prior impression rating generates the prediction error.
- Evaluation: Updating the affective evaluation of the out-group helper (trial-by-trial emotion ratings toward him) and, downstream, the empathic response in anterior insula to a new out-group member's pain.

**Partner type:** human (Male confederates of Swiss (in-group) or Balkan (out-group) descent were physically present in the scanner room; the potential helper's decisions followed a fixed experimenter-set schedule (help on 15 of 20 trials in random order), and the pain targets before and after the intervention were different confederates. Participants and confederates were told they would not meet afterwards.)

**Setting:** lab

**Stimuli:** Colored arrow cues and lightning-bolt symbols indicating who would receive painful electrical stimulation; intact vs. crossed-out lightning bolt symbols indicating the helper's decision to keep or give up five Swiss francs, highlighted by a yellow square; the helper's name (typical Balkan or typical Swiss name) as the group cue; a visual-analog emotion rating scale; impression rating scale (6-54 points) collected before scanning; Empathic Concern subscale of the Interpersonal Reactivity Index collected after scanning.

### Main results and effect sizes

- Manipulation check: participants had more positive impressions of in-group than out-group members before scanning (F(1,36) = 12.5; experimental group t(1,19) = 2.6; control group t(1,17) = 2.5; effect sizes not reported, test statistics only)
- Emotions toward the out-group helper (experimental group) became more positive than emotions toward the in-group helper (control group), particularly in the first half of the intervention (Treatment x Trial x Half, T = 2.1; Treatment x Trial in first half, T = -1.95; second half, T = 1.29; effect sizes not reported)
- Preintervention out-group empathy deficit replicated: left anterior insula responded more strongly to in-group than out-group pain (experimental group T = 6.16, Z = 4.14, SV FWE-corrected; control group T = 5.71, Z = 3.9, SV FWE-corrected)
- Intervention effect: the Group (in/out) x Time (pre/post) x Treatment (experimental > control) interaction was significant in bilateral anterior insula, stronger on the left (T = 4.72, Z = 4.13, SV FWE-corrected)
- Group x Time interaction was significant in left anterior insula in the experimental group alone (T = 4.41, Z = 4.15, SV FWE-corrected) but produced no significant activation in the control group even at P < 0.05 uncorrected; the change was driven by out-group post > pre (experimental > control, left AI T = 4.25, Z = 3.8, SV FWE-corrected), with no group difference for in-group conditions even at P < 0.05 uncorrected
- The left AI signal that changed with the intervention correlated with self-reported trait empathy on the Empathic Concern scale (r(38) = 0.39)
- Trial-by-trial model-derived prediction errors at the moment the helper's decision was revealed tracked activity in right anterior insula (T = 4.56, Z = 4.01, SV FWE-corrected)
- Trial-by-trial emotion ratings tracked an overlapping right anterior insula region (T = 4.7, Z = 4.1, SV FWE-corrected)
- Individual right-AI prediction-error betas predicted the magnitude of the left-AI intervention effect (T = 5.28, Z = 4.52, SV FWE-corrected), overlapping the actual intervention effect
- Bootstrapped mediation: the path from the prediction error signal via the neural increase in positivity to the intervention effect was significant (indirect effect B = 3.4, 95% CI [0.15, 7.9]), and the direct path became nonsignificant after controlling for it (authors describe this as full mediation)
- Hierarchical regression: prediction-error-related activity in the first five intervention trials alone accounted for 62.5% of the variance in the intervention effect (F(1,19) = 11.5; B = 7.03, SE B = 2.07, standardized beta = 0.63, T = 3.4) and remained the only significant predictor when trials 6-10, 11-15 and 16-20 were added (R-squared change = 0, 0.017 and 0.023 respectively)
- Individual intervention effects were predicted by the PE signal elicited by the first (B = 3.04, T = 2.43, FDR-corrected P = 0.053) and second (B = 4.4, T = 2.9, FDR-corrected P = 0.038) positive learning experience, but not by the third (B = 2.6, T = 1.06) or fourth (B = 0.36, T = -0.12), controlling for preceding non-help trials

**Effect sizes:**

- r(38) = 0.39 (left AI intervention-sensitive response vs. Empathic Concern score); R-squared = 0.625 for PE activity in trials 1-5 predicting the intervention effect, with R-squared change = 0 (model 2), 0.017 (model 3), 0.023 (model 4); standardized beta = 0.63, 0.62, 0.54, 0.48 for PE trials 1-5 across the four hierarchical models; unstandardized B = 7.03 (SE 2.07), 6.98 (SE 2.2), 6.09 (SE 2.6), 5.46 (SE 2.75) for the same predictor; mediation indirect effect B = 3.4, 95% CI [0.15, 7.9]; single-experience regressions B = 3.04, 4.4, 2.6, 0.36 for the first through fourth positive experience. All imaging results are reported only as T and Z statistics with no standardized effect size; the behavioral impression and emotion-rating analyses report only F and T statistics.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a single confederate helper; an out-group member of Balkan descent in the experimental group, an in-group member of Swiss descent in the control group) [social] |
| Source content | social = the helper's costly action/policy (giving up 5 Swiss francs to cancel the shock, or keeping the money); non-social = the resulting outcome experienced by the participant (shock canceled vs. shock delivered). The prediction error is computed over an outcome value scale, but the outcome is entirely produced by another agent's choice, so source content is coded joint action/policy + outcome. [**joint**] |
| Target type | other (the helper) -> **joint** with group (the out-group as a category), because the learned change is measured on a NEW out-group individual who was absent during the intervention (explicit generalization test) [social] |
| Target content | state (affective/evaluative state) -- the participant's positivity toward the helper, indexed trial-by-trial by emotion ratings; this mediated state then changes the empathic (insula) response to observed pain. [social] |

## Algorithmic level

**Winning model:** Modified Rescorla-Wagner delta-rule prediction error model with individualized prior expectation: delta_t = alpha(lambda_t - V_t), with alpha fixed at 0.3, lambda_t = 54 on helping trials and 6 on non-helping trials (the maximum and minimum of the 6-54 impression scale), and V_1 set to each participant's own pre-scan impression rating of the relevant confederate (out-group score in the experimental group, in-group score in the control group) rather than to zero. No free parameters were estimated; robustness was reported for alpha = 0.2 and 0.4.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule prediction error model)

**Class:** prediction error learning (value updating from experienced outcomes)

**MB / MF / Bayesian:** MF (model-free)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate) = 0.3, fixed by convention rather than estimated, with reported robustness at 0.2 and 0.4; lambda_t (outcome value) = 54 on helping trials and 6 on non-helping trials, set to the maximum and minimum of the impression scale; V_1 [S] (starting prediction) = each participant's own average pre-scan impression rating of the out-group confederate (experimental group) or in-group confederate (control group), used instead of V_1 = 0. There is no choice rule and no inverse-temperature/beta parameter, because the participant makes no decisions during the intervention. Mean fitted values are not applicable and are not reported, since no parameter was fitted.

**Update rule (LLM generated):**

```text
δ_t = α(λ_t − V_t), where V_t corresponds to the value V predicted by all stimuli presented in trial t, λ_t corresponds to the value of the outcome in trial t, and α corresponds to the learning rate; α = 0.3; λ_t = 54 in helping trials and λ_t = 6 in nonhelping trials (Materials and Methods, 'Prediction Error Model', pp. 84-85)
```

**Social term (LLM generated):**

```text
'To capture individual variability in prior expectations, V1 was equal to each participant's average out-group score (experimental group) or in-group score (control group) on the impression scale' (Materials and Methods, p. 85)
```

**Social parameter(s):** V_1 [S], the individualized starting prediction: each participant's own pre-scan impression rating of the specific in-group or out-group confederate is used as the prior expected value, so the group-based social prior (more negative for out-group members) directly scales the size of the positive prediction error elicited by help. This is the only social element of the model; alpha and lambda are not group-specific.

### Model comparison

[{"name": "Modified Rescorla-Wagner delta-rule PE model with individualized starting prediction (V1 = participant's own impression rating), alpha fixed at 0.3", "family": "Rescorla-Wagner", "n_params": 0, "metric": "none - no formal model comparison was performed"}] Only this one model was implemented. Two alternative learning rates (alpha = 0.2 and alpha = 0.4) were reported as robustness checks and described as giving very similar prediction-error-related effects, and the authors contrast their individualized V1 with the traditional assumption V1 = 0, but no model was formally compared against another and no fit index is reported for any variant.

**Comparison metric:** none - no formal model comparison, no BIC/AIC/LOOIC/exceedance probability/cross-validation/LRT is reported anywhere in the main text

**Fitting method:** params-calculated-independently - the learning rate was assumed (0.3) rather than estimated, outcome values were set to the scale boundaries, and the starting prediction was taken directly from each participant's pre-scan impression rating; no maximum likelihood or Bayesian estimation was performed

**Fitted data:** neural activity (trial-by-trial model-derived prediction errors were used as parametric regressors against fMRI BOLD at the time the helper's decision was revealed). The model was not fit to choice behavior, because participants made no choices in the intervention. Self-report emotion ratings were used separately: as an independent parametric regressor and, per the Methods, as the basis for an additional prediction error estimate said to confirm the applied learning rate (that check is in Supporting Information, which is not available here).

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) combined with univariate GLM contrasts; bootstrapped mediation analysis on extracted cluster betas

**Analysis type:** both - hypothesis-driven small-volume FWE correction within bilateral anatomical masks of the entire insular cortex (AAL atlas) for the reported effects, with whole-brain results stated to be in Tables S2-S7 (not available here)

**Contrasts:**

- Preintervention in-group pain > out-group pain: left AI (experimental T = 6.16, Z = 4.14
- control T = 5.71, Z = 3.9
- SV FWE-corrected)
- Group (in/out) x Time (pre/post) x Treatment (experimental > control): bilateral AI, stronger left (T = 4.72, Z = 4.13, SV FWE-corrected)
- Group x Time within the experimental group: left AI (T = 4.41, Z = 4.15, SV FWE-corrected)
- same interaction within the control group: no significant activation even at P < 0.05 uncorrected
- Out-group post > pre, experimental > control: left AI (T = 4.25, Z = 3.8, SV FWE-corrected)
- in-group post > pre, experimental vs. control: null even at P < 0.05 uncorrected
- Trialwise prediction error parametric regressor at helper's decision: right AI (T = 4.56, Z = 4.01, SV FWE-corrected)
- Trialwise emotion rating parametric regressor: right AI (T = 4.7, Z = 4.1, SV FWE-corrected), overlapping the PE cluster
- Individual right-AI PE betas regressed on the left-AI intervention effect: left AI (T = 5.28, Z = 4.52, SV FWE-corrected)
- Less significant striatal effects are mentioned as reported in Table S7 and SI Discussion, which are not available here

**Key regions:** Bilateral anterior insular cortex throughout: left AI carries the preintervention out-group empathy deficit and the pre-to-post intervention increase in empathy for out-group pain; right AI encodes the trialwise prediction error and the trialwise increase in positive emotion toward the helper in an overlapping cluster, and right-AI prediction error magnitude predicts the left-AI intervention effect. Striatal effects are described as less significant and deferred to the Supporting Information.

### Peak coordinates (MNI)

unavailable - not in main text or supplement. The main text reports only T and Z values and directs readers to Tables S2-S7 for whole-brain coordinate tables; no Supporting Information file exists for this paper in the papers/ folder (the archived PDF contains only the six article pages, 80-85), so no MNI coordinate could be verified.

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** Healthy adult men (Swiss majority-group community/university sample in Zurich, Switzerland); no clinical group, no developmental sample (Mean age 22.7 years (SE 0.41); exact age range not reported)

**Sample size:** N = 40 healthy men (mean age 22.7 years, SE 0.41), randomly assigned to an experimental group (out-group helper) or a control group (in-group helper) with no age difference between groups (t(38) = -0.34). Two control-group datasets were excluded for technical problems during fMRI acquisition, leaving N = 38 analyzed (experimental n = 20, control n = 18, as implied by the reported degrees of freedom F(1,36), t(1,19) and t(1,17)).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "Although the exact number of experiences should be taken with a grain of salt, it is unlikely that these findings reflect noise"
- "The complex experimental setup (including cover story and confederates) did not allow for repeating the empathy measure for a second time to test for long-term effects"
- the authors note that they cannot demonstrate durability and can only argue that "it is conceivable that learning interventions like ours might elicit lasting intervention effects"
- the sample was restricted by design to men ("We chose a male instead of a gender-mixed participant group because it allowed us to also choose male confederates and avoided the potential complications of gender-mixed pairing of participants and confederates"), with testing in males justified as "more conservative" because "males are less likely to simulate others' emotional state on the neural level"
- "Two datasets of the control group had to be excluded because of technical problems during fMRI data collection"
- the discussion of lateralization is deferred to Supporting Information rather than resolved.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | shared |

## Fields flagged low or medium confidence

- coordinates_peak - HIGH confidence that no coordinates appear in the main text and that no Supporting Information file exists locally; LOW confidence about what Tables S2-S7 actually contain, since they could not be inspected. | model_params and winning_model - HIGH for alpha = 0.3, lambda = 54/6 and V_1 = impression rating, all stated verbatim in Methods; MEDIUM for the value-update rule V_{t+1} = V_t + delta_t, which is inferred because the paper prints only the delta equation. | wc_rule8 - MEDIUM; scored Partial because the Methods explicitly state that "additional prediction error estimates based on the emotion ratings confirmed the applied learning rate (SI Results)", a claim that cannot be verified without the SI. | model_mb_mf - MEDIUM; the paper never uses the model-based/model-free vocabulary, but a fixed-learning-rate delta rule over experienced outcomes is model-free by construction. | players and n_players - MEDIUM; the paper states that the in-group and out-group members were "represented by different individuals" before and after the intervention and that the learning was "initiated by one representative of the out-group" while empathy increased for "another representative", but it never states explicitly whether the helper was the same individual as the preintervention out-group target. | sample_size subgroup split (20 vs 18) - MEDIUM; not stated in words, derived from the reported degrees of freedom F(1,36), t(1,19) and t(1,17) together with the statement that two control datasets were excluded. | population_age_range - MEDIUM; only mean 22.7 and SE 0.41 are given, no range. | effect_size - HIGH for the values listed; note that most inferential claims in this paper are supported by T and Z statistics only. | Publication year - HIGH; the archived filename says 2015 (online-first) but the article itself is PNAS January 5, 2016, vol. 113, no. 1, pp. 80-85, so 2016 is used.

---

Study ID `0d578295c13a21f19_s1` · [Open this study on the review website](../index.html#paper/hein2016a)
