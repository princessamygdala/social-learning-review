# Jiang et al. (2023), Study 2 of 2

**Neurocomputational mechanism of real-time distributed learning on social networks**

Jiang, Y., Mi, Q., & Zhu, L. (2023). Neurocomputational mechanism of real-time distributed learning on social networks. Nature Neuroscience, 26(3), 506-516. https://doi.org/10.1038/s41593-023-01258-y

2023 · peer-reviewed journal · [DOI: 10.1038/s41593-023-01258-y](https://doi.org/10.1038/s41593-023-01258-y)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](jiang2023a.md) · Study 2

Tags: behavioral, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the same degree-centrality-modulated DeGroot observational learning is observed when the network structure is learned beforehand through a friendship-learning task rather than displayed as a sociogram during the game.

**Study focus (LLM generated):** Follow-up behavioral control study: whether the same network-structure-modulated observational learning occurs when the sociogram is learned beforehand rather than displayed on screen during the game.

**Task description:** Participants first learned the structures of the social networks and then played the same real-time distributed learning game as in the main experiment, but with no sociogram displayed at any point during the game. Details beyond this one-sentence description are reported only in Supplementary Note 3, which was not accessible.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other/group; network neighbors' observed binary choices, with the network structure held in memory rather than displayed |
| Target (learns about) | world; which of two bags (the unknown binary state) was selected |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β (learning rate modulated by PC 1, the relative-degree component), γ, λ (assumed identical to the main experiment) |
| Y, fit to | choice behavior (by implication from 'the choice data ... were also best explained by the DeGroot learning model'); no other data types are mentioned |

## Computational level

**Players:** Not reported in the accessible text beyond the total N = 91; the main experiment ran in groups of seven and the paper states participants played 'the same distributed learning game', but the group composition of this follow-up could not be confirmed.

**Agent constellation:** Network

**Topic (LLM generated):** Groups, identity and social structure; Norms, conformity and collective influence; Advice, instruction and communicated information; Social networks; Social transmission and cascades; Social cue integration [medium confidence]

**Agent goal:**

- Prediction: Predicting neighbors' choices, with the action prediction error driving updating as in the DeGroot model that best explained the follow-up choice data.
- Inference: Inferring which bag was selected from one's private signal and neighbors' choices, with the network structure held in memory rather than displayed.
- Evaluation: Weighting each neighbor's observation by relative degree centrality recalled from the previously learned network structure.

**Partner type:** human (The paper says subjects 'played the same distributed learning game', implying real co-players as in the main experiment, but the group composition of the follow-up is not confirmed in the accessible text.)

**Setting:** unclear

**Stimuli:** Not reported in the accessible text. By implication the same blue/yellow ball private signals and neighbors' binary choices as the main experiment, but without the on-screen network display; the network structures were learned in advance. Details in Supplementary Note 3, not accessible.

### Main results and effect sizes

- "The choice data were largely consistent with those seen in the original experiment and were also best explained by the DeGroot learning model" (Discussion, citing Supplementary Note 3). No statistics, fit indices or figures for this study appear in the accessible text.

**Effect sizes:**

- Not reported in the accessible text; all statistics for this follow-up are in Supplementary Note 3, which was not accessible.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (network neighbors) / group [social] |
| Source content | action/policy - the neighbor's binary choice [social] |
| Target type | world - which of two bags was selected [non-social] |
| Target content | state (world state) [non-social] |

## Algorithmic level

**Winning model:** DeGroot learning model (stated in the Discussion as the best-fitting model for this follow-up; the formula is assumed identical to the main experiment but this was not verifiable, and no fitted parameter values are given in the accessible text)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / delta-rule error-driven update with a relative-degree-scaled learning rate (assumed identical to the main experiment; not separately specified in the accessible text)

**Class:** prediction error learning (observational learning) with a socially weighted learning rate

**MB / MF / Bayesian:** MF (by implication from the main experiment's DeGroot model; not separately stated for this follow-up)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Not reported in the accessible text; presumed alpha, beta [S], gamma, lambda as in the main experiment, but no parameter list or fitted values for this follow-up appear outside Supplementary Note 3, which was not accessible.

**Update rule (LLM generated):**

```text
Not restated for Experiment 2; Supplementary Note 3 says 'We conducted model estimation and compared the DeGroot learning model with two sets of alternatives' and that choices 'were still best explained by a DeGroot learning model modulated by variances aligned with degree centralities', i.e. the Experiment 1 rule E^k_{i, s}(B) = E^{k−1}_{i, s}(B) + β × RD^k_{i, s} × [B^k_{i, s} − E^{k−1}_{i, s}(B)] with PC 1 in place of RD (Main text Methods, 'DeGroot learning model'; Supplementary Note 3, 'Model-based analyses', Supplementary Fig. 10)
```

**Social term (LLM generated):**

```text
As in Experiment 1: β × RD × [B^k − E^{k−1}(B)], with the learning-rate modulator operationalized as PC 1 of the node metrics ('RD was almost perfectly correlated with PC 1'; Supplementary Note 3)
```

**Social parameter(s):** Presumed beta [S] scaled by relative degree RD, as in the main experiment; not separately reported for this follow-up in the accessible text.

### Model comparison

Not reported in the accessible text. The Discussion states only that the choice data 'were also best explained by the DeGroot learning model', which implies a comparison set, but the models compared and their fit statistics are in Supplementary Note 3, which was not accessible.

**Comparison metric:** Not reported in the accessible text (Supplementary Note 3 not accessible).

**Fitting method:** Not reported in the accessible text (Supplementary Note 3 not accessible); presumed individual-level maximum likelihood fitting as in the main experiment.

**Fitted data:** choice behavior (by implication from 'the choice data ... were also best explained by the DeGroot learning model'); no other data types are mentioned

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | No |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** behavioral (no neuroimaging)

**Population:** Not reported in the accessible text; presumed university student volunteers as in the main experiment (Not reported in the accessible text)

**Sample size:** N = 91 (stated in the Discussion). No demographic breakdown, exclusion criteria or group structure is given in the accessible text.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- None reported specifically for this follow-up
- it is itself presented as the authors' response to the limitation that "Social animals normally do not have the graph visualization of social relationships during decision-making and usually acquire such information through a slow learning process"

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- Every model-related and design-related field in this row is LOW confidence, because the study is described in a single sentence in the Discussion and its full report (Supplementary Note 3) was not accessible. Specifically LOW: players, stimuli, all_models_tested, model_params, social_param, model_comparison_metric, how_model_fit, model_family, model_class, model_mb_mf, effect_size, main_result detail. HIGH only for: sample_size (N = 91), method (behavioral), winning_model identity (DeGroot, stated directly), and the fact that the sociogram was not displayed. wc_rule2/4/7 scored Partial and wc_rule3/5/6/8/9 scored No because the accessible text asserts only that a model comparison happened and that DeGroot won, with nothing shown; wc_rule10 is Yes because the paper's OSF deposit (https://osf.io/8rbs4/) is stated to cover the data and code supporting the findings of the study.

---

Study ID `4b2109273a80034e7_s2` · [Open this study on the review website](../index.html#paper/jiang2023b)
