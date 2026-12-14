# Allidina et al. (2025), Study 2 of 3

**Experience shapes the granularity of social perception: Computational insights into individual and group-based representations**

Allidina, S., Mack, M. L., & Cunningham, W. A. (2025). Experience shapes the granularity of social perception: Computational insights into individual and group-based representations. *Journal of Experimental Psychology: General*, *154*(8), 2257–2271. https://doi.org/10.1037/xge0001770

2025 · peer-reviewed journal · [DOI: 10.1037/xge0001770](https://doi.org/10.1037/xge0001770) · [code/repository](https://osf.io/uj9e7/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](allidina2025a.md) · Study 2 · [Study 3](allidina2025c.md)

Tags: code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The split replicated with real monetary consequences, so the coarseness of some participants' social representations is not an artifact of hypothetical stakes. Some learners simply stop at the category level even when accuracy is worth money.

**Research question (LLM generated):** Whether the same split between group-level and individuated representations appears when the outcomes at stake are financially real.

**Study focus (LLM generated):** Social categorization learning — replication of Study 1 with real monetary incentives; how people form group-based versus individuated representations of novel social group members.

**Task description:** Identical to Study 1, except monetary outcomes were real (up to \$10 bonus). Participants encountered alien people from two groups and chose to cooperate or avoid; feedback was approach-contingent.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (alien group members); cooperation/defection outcome feedback (real monetary consequences) |
| Target (learns about) | Other (individual aliens) and group (alien social groups); cooperativeness traits and category membership |
| f, model | connectionist or network learning |
| θ, parameters | r, β, d, τ, η, initial attention |
| θ, social parameter | Initial attention weight |
| Y, fit to | choice behavior (trial-by-trial approach/avoid decisions) |

## Computational level

**Players:** Single agent (participant), multi-target (8 aliens across 2 groups in Phase 1; 8 aliens across 2 groups in Phase 2)

**Agent constellation:** Group (Identical design to Study 1 (8 aliens across 2 groups, one-at-a-time encounters with real monetary outcomes); same Group rationale applies.)

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Group attributes and stereotypes; Intergroup impression formation; Trait and impression learning

**Agent goal:**

- Prediction: Predicting whether cooperating with the currently presented alien will yield +1 or -1 point of real money.
- Inference: Inferring individual aliens' cooperation rates and the two groups' average cooperativeness, and the grain (individual versus group) at which to represent them.
- Evaluation: Assigning positive or negative valence to each alien / group cluster, which drives the approach-versus-avoid choice.

**Partner type:** artificial (Computer-generated alien avatars with fixed cooperation probabilities; scripted stimuli, not real counterparts.)

**Setting:** online

**Stimuli:** Alien faces with distinctive features, varying in skin color (green/blue = group membership) and individual identity; binary feedback (+1/-1 points translating to real money)

**Keywords:** social categorization, individuation, approach-contingent feedback, stereotypes, computational modeling

### Main results and effect sizes

- Main Results:
- Replication of Study 1: main effects of alien group (χ² = 79.91, p < .001) and alien type (χ² = 74.78, p < .001)
- Interaction of group × type (χ² = 214.84, p < .001)
- Group differentiation significant for extreme and early neutral aliens but not late neutral aliens
- SUSTAIN cluster distributions replicated Study 1 pattern (peaks at 2 and 12 clusters)

**Effect sizes:**

- No standardized effect sizes reported (chi-square tests only).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (alien group members) [social] |
| Source content | outcome (cooperation/defection; +1/-1 points with real monetary bonus) [non-social] |
| Target type | other (individual alien group members) / group (alien social groups) [social] |
| Target content | state (mental state; cooperativeness/character trait) + stimulus (category membership) [social] |

## Algorithmic level

**Winning model:** SUSTAIN (6 params: r, β, d, τ, η, initial attention weight)

**Family:** connectionist or network learning

**Family, as the paper names it (from the paper):** Network model of category learning (SUSTAIN)

**Class:** Category learning / cluster-based representation formation

**MB / MF / Bayesian:** N/A

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- r: attentional weighting parameter
- β: cluster competition parameter
- d: decisional consistency parameter
- τ: threshold for creating a new cluster
- η: learning rate for cluster, attention weight, and connection weight updating
- initial attention: initial attention to group vs. identity dimensions
- All 6 parameters fit individually per participant
- Mean fitted values in Supplemental Table 2 (not accessible)

**Social parameter(s):** Initial attention weight — controls relative attention to group membership vs. individual identity.

**Social parameter, fitted value:** Initial attention weight

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| SUSTAIN | Network category learning model | 6 | log likelihood (MLE) |

**Comparison metric:** Log likelihood (MLE); no model comparison.

**Fitting method:** individual-level-fit

**Fitted data:** choice behavior (trial-by-trial approach/avoid decisions)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (feedback structure: approach-contingent/partial vs full feedback about aliens (randomly assigned); individual differences (symbolic racism, motivation to control prejudice) analyzed correlationally)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N = 119 (after exclusions from 146 recruited; Amazon Mechanical Turk; 7 excluded for prior participation in Study 1; same latency/response exclusion criteria as Study 1)

**Publication type:** peer-reviewed journal

**Preregistered:** No

**Role of modeling:** outcome / biomarker (Participants in the approach-contingent/partial-feedback condition formed more categorical (group-based) and fewer person-based clusters than full-feedback participants, an effect strongest among those higher in symbolic racism / lower internal motivation to control prejudice.)

**Code / repository:** [https://osf.io/uj9e7/](https://osf.io/uj9e7/)

**Limitations (from the paper):**

- Same as Study 1 (authors discuss all studies together in the Discussion/Constraints on Generality section).

**Future directions (from the paper):**

- explore mechanisms through which prejudice individual differences predict behavior
- examine whether pattern holds in categories unrelated to skin color / nonsocial
- directly manipulate motivations to isolate causal effects on abstraction
- examine whether effects hold across cultures
- expand to other behaviors indicating competence or sociability

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM confidence — exact fitted parameter values reported only in Supplemental Table 2 which is not accessible
- effect_size: LOW confidence — no standardized effect sizes reported; only unstandardized regression coefficients and chi-square tests
- social_param: MEDIUM confidence — initial attention weight identified as social parameter based on inference from model description; not explicitly labeled "social parameter" by authors
- wc_guidelines Rule 5 (Study 3): MEDIUM — authors mention fixing parameters for "parameter recoverability" but no formal recovery analysis described

---

Study ID `a549906e29a2f9bf5_s2` · [Open this study on the review website](../index.html#paper/allidina2025b)
