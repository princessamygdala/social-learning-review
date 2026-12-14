# Lamba et al. (2026), Study 2 of 2

**Dissociable computational mechanisms of generalized and social anxiety in social interaction**

Lamba, A., & Saxe, R. (2026). Dissociable computational mechanisms of generalized and social anxiety in social interaction. PsyArXiv. https://doi.org/10.31234/osf.io/sdfn8_v2

2026 · preprint · [DOI: 10.31234/osf.io/sdfn8_v2](https://doi.org/10.31234/osf.io/sdfn8_v2)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](lamba2026a.md) · Study 2

Tags: preregistered, preprint, online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether the association between social anxiety and increased acceptance of disadvantageous, unfair offers (reduced disadvantageous inequity aversion) replicates in an independent, previously collected dataset in which participants played the ASE game with only the consistent high- and low-bidding partners.

**Study focus (LLM generated):** Replication in an independent dataset: social anxiety and acceptance of disadvantageous offers (reduced disadvantageous inequity aversion) when learning the policies of a fixed high-bidding and a fixed low-bidding partner in the ASE game

**Task description:** Previously collected dataset (Lamba, Houlihan & Saxe, 2025) in which participants played the ASE game with the two consistent partner agents only (a fixed high-bidding and a fixed low-bidding agent) and no dynamic agents; on each round both players earn their bid only if one selects the high and the other the low offer, otherwise both earn \$0. Participants also completed the SIAS social anxiety scale.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (partner agent presented as a human online partner): the partner's high/low bid on each round, revealed through the joint monetary outcome (own and partner earnings, \$0 on miscoordination) |
| Target (learns about) | other: each partner's fixed bidding policy (always high or always low), represented as a belief over the complementary bid to play with that partner |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | not stated for this dataset; DIA is the only parameter reported (the variant is either Decay-IA, 6 params, or the full Decay-CA-IA, 8 params) |
| Y, fit to | choice behavior (binary high vs low bid) |

## Computational level

**Players:** Single agent (participant), multi-target (2 computer-controlled partner agents; dyadic interaction on each round)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Cooperation, collaboration and coordination; Fairness and inequity; Intention and goal inference

**Agent goal:**

- Prediction: Predicting whether each of the two fixed partners will bid high or low (partner-specific belief over the complementary coordination policy)
- Inference: Inferring each partner's fixed bidding policy (coercive high versus deferential low) from the outcomes of repeated rounds
- Evaluation: Evaluating the utility of coordinating on a disadvantageous or advantageous unequal split (Fehr-Schmidt disadvantageous and advantageous inequity aversion penalizing the coordination policy)
- Action / policy: Selecting the high or low offer on each round (softmax over the belief mean with a bias term) so as to coordinate, or refusing to comply with the high-bidding partner

**Partner type:** artificial (Two preprogrammed computer agents (fixed high-bidding and fixed low-bidding) presented as online partners; described as the consistent-policy agents of the main study without the dynamic agents)

**Setting:** online

**Stimuli:** as in the main study (unequal monetary split bar, partner avatars/usernames, outcome screen); exact stimulus details for this dataset are not restated in this paper

### Main results and effect sizes

- Coordination was lower with the coercive high-bidding agent than the deferential low-bidding agent (t = 12.200), replicating the main study
- SA predicted increased coordination with the high-bidding agent (t = 4.762) but did not affect coordination with the low-bidding agent
- A B-RL model fitted to this dataset linked SA to lower DIA parameter estimates (t = -2.111), replicating the main study's parameter result
- Predicted effects were preregistered (https://osf.io/ywaq6/overview)

**Effect sizes:**

- Only t statistics reported (t = 12.200; t = 4.762; t = -2.111). No d, r, beta or R-squared.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (one of two partner agents, computer controlled, presented as online partners) [social] |
| Source content | action/policy (partner's high or low bid, revealed through the round outcome) and outcomes (own and partner's earnings, **joint**) [social] |
| Target type | other (each partner) [social] |
| Target content | action/policy (the partner's fixed bidding policy / the complementary coordination policy) [social] |

## Algorithmic level

**Winning model:** B-RL model with a DIA parameter, described only as 'a B-RL model'; which Table 1 variant (Decay-IA or the full Decay-CA-IA) was fitted to this dataset is not stated, and no model comparison is reported for it. Formula presumed identical to the main-study model (see row 1) but not confirmed for this dataset.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating (beta-Bernoulli conjugate posterior per partner) with valence-dependent decay and a Fehr-Schmidt inequity-aversion term; softmax choice (assumed identical to row 1; variant not stated)

**Class:** belief updating about a partner's policy with social-preference modulation of choice

**MB / MF / Bayesian:** Bayesian (authors label it Bayesian reinforcement learning, B-RL; approximates probabilistic inference over each partner's policy; not a model-based/model-free RL contrast)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Not reported for this dataset. The only parameter discussed is DIA [S] (disadvantageous inequity aversion), regressed on SA (t = -2.111). Whether CA parameters were included is not stated.

**Update rule (LLM generated):**

```text
Methods, 'Computational modeling' / 'Full model' (Decay-CA-IA, the winning model): per-partner beta-Bernoulli posterior with prior Beta(1,1), 'α_{j, t}, β_{j, t} = { α_{j, t} + 1, high bid policy; β_{j, t} + 1, low bid policy }'; full-model hyperparameter update: 'α_{j, t+1} = a_{j, t} ∙ (γ_high − AIA ∙ U_advan_{j, t}) ∙ CA_high + (1 − CA_high) ∙ a_{k, t}' and 'β_{j, t+1} = β_{j, t} ∙ (γ_low − DIA ∙ U_disadvan_{j, t}) ∙ CA_low + (1 − CA_low) ∙ β_{k, t}'; belief mean 'μ_{j, t} = (α_{j, t})/(α_{j, t} + β_{j, t})'; choice 'p(high bid) = e^{ζ*μ_{j, t}} / (e^{ζ*μ_{jt}} + e^{ζ*ψ})', 'p(low bid) = 1 − p(high bid)'. Beliefs are not incremented after miscoordination trials.
```

**Social term (LLM generated):**

$$
\prime \beta _{j,t+1} = \beta _{j,t}  (\gamma _{low} - DIA  U_{disadvan}_{j,t})  CA_{low} + (1 - CA_{low})  \beta _{k,t}\prime
$$

**Social parameter(s):** DIA [S]: disadvantageous inequity aversion, which decays the coordination policy in proportion to how much less the participant earned than the partner; lower DIA in higher-SA participants indexes increased acceptance of disadvantageous offers.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| B-RL model with DIA (variant unspecified) | beta-Bernoulli Bayesian belief updating with decay and inequity aversion | not stated for this dataset (6 if Decay-IA, 8 if full model) | none reported for this dataset |

**Comparison metric:** none reported for this dataset

**Fitting method:** presumably individual-level MLE as in the main study; not stated for this dataset

**Fitted data:** choice behavior (binary high vs low bid)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural (online; Prolific, jsPsych/JATOS)

**Population:** general population online adults with dimensional self-reported social anxiety (SIAS); details not restated in this paper (not reported)

**Sample size:** N = 675 (previously collected online dataset, Lamba, Houlihan & Saxe, 2025); demographics not reported in this paper

**Publication type:** preprint

**Preregistered:** Yes (Open Science Framework, prior to data collection: sample size, exclusion criteria, analyses, predicted behavioral and computational effects; links https://osf.io/ywaq6 and https://osf.io/9u32k)

**Code / repository:** not reported

**Limitations (from the paper):**

- the current task used deterministic computer-controlled agents to control variance in partner game play
- because these strategies were predetermined and fixed, participant strategies could not influence their partners' game play
- this previous dataset included the consistent high- and low-bidding agents (but did not include dynamic agents)

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | structural; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- winning_model, model_family, model_params, how_model_fit, all_models_tested (the paper says only 'a B-RL model' for this dataset; details inferred from the main study; LOW); wc_rule4 (fitting assumed as in main study; MEDIUM); wc_rule2/3/5/6/7/8 scored No because nothing is reported for this dataset, although the main-study checks may have been run on it (MEDIUM); task_description and stimuli (reconstructed from the main-study description plus the statement that dynamic agents were absent; MEDIUM); sample_size demographics (not restated; HIGH that they are absent here); population_category (assumed the same Prolific-type online sample as Lamba et al., 2025; not stated; LOW)

---

Study ID `eaad0dd30c1b64932_s2` · [Open this study on the review website](../index.html#paper/lamba2026b)
