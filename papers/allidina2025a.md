# Allidina et al. (2025), Study 1 of 3

**Experience shapes the granularity of social perception: Computational insights into individual and group-based representations**

Allidina, S., Mack, M. L., & Cunningham, W. A. (2025). Experience shapes the granularity of social perception: Computational insights into individual and group-based representations. *Journal of Experimental Psychology: General*, *154*(8), 2257–2271. https://doi.org/10.1037/xge0001770

2025 · peer-reviewed journal · [DOI: 10.1037/xge0001770](https://doi.org/10.1037/xge0001770) · [code/repository](https://osf.io/uj9e7/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](allidina2025b.md) · [Study 3](allidina2025c.md)

Tags: code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People differ in the grain of the social representations they form: some settle on group-level categories while others build person-level ones, and only the latter can tell apart members whose behavior is unremarkable. Group-based perception can arise as a by-product of how learning is organized, without any motivational commitment to the categories.

**Research question (LLM generated):** Whether experience with individual members of novel groups leads people to represent those members as individuals or to collapse them into group categories.

**Study focus (LLM generated):** Social categorization learning — how people form group-based versus individuated (person-based) representations of novel social group members through experience with approach-contingent feedback.

**Task description:** Participants encountered alien people belonging to two visually distinct groups (green vs. blue skin) one at a time and chose whether to cooperate with each alien. If they chose to cooperate, the alien either gave or took 1 point; if they chose not to cooperate, no information was provided (approach-contingent feedback). Cooperation rates varied both within and between groups. Phase 1 included extreme aliens; Phase 2 replaced extreme aliens with neutral ones.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (alien group members); cooperation/defection outcome feedback |
| Target (learns about) | Other (individual aliens) and group (alien social groups); cooperativeness traits and category membership |
| f, model | connectionist or network learning |
| θ, parameters | r, β, d, τ, η, initial attention |
| θ, social parameter | Initial attention weight |
| Y, fit to | choice behavior (trial-by-trial approach/avoid decisions) |

## Computational level

**Players:** Single agent (participant), multi-target (8 aliens across 2 groups in Phase 1; 8 aliens across 2 groups in Phase 2)

**Agent constellation:** Group (Participant encounters, one at a time but repeatedly across trials, multiple alien individuals (8 total) belonging to two visually distinct groups; no network/graph structure or hierarchy is modeled, and exposure is not a strict sequential cascade -- fits Group (multi-target learning about a population of others).)

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Group attributes and stereotypes; Intergroup impression formation; Trait and impression learning

**Agent goal:**

- Prediction: Predicting, for each alien encountered, whether cooperating with it will result in gaining or losing 1 point.
- Inference: Inferring the cooperativeness of each individual alien and of each skin-color group, and inferring at what grain (individual versus group) the aliens should be represented.
- Evaluation: Assigning positive or negative valence to each alien / group cluster, which drives the approach-versus-avoid response.

**Partner type:** artificial (Computer-generated alien avatars with fixed cooperation probabilities (0.9/0.8/0.6/0.5 in the good group, 0.6/0.5/0.3/0.2 in the bad group); scripted stimuli, not real counterparts.)

**Setting:** online

**Stimuli:** Alien faces with distinctive features (face shape, eyes, mouth, nose), varying in skin color (green/blue = group membership) and individual identity; binary feedback (+1/-1 points)

**Keywords:** social categorization, individuation, approach-contingent feedback, stereotypes, computational modeling

### Main results and effect sizes

- Main Results:
- Participants learned to differentiate good and bad groups (main effect of group: Study 1 χ² = 49.23, p < .001)
- Interaction of alien group and alien type (Study 1: χ² = 80.75, p < .001): group differentiation was larger for extreme aliens than neutral aliens
- SUSTAIN cluster distribution showed peaks at 2 clusters (group-based) and 12 clusters (fully individuated)
- Participants with 2 clusters could not distinguish neutral members across groups; those with >2 clusters correctly differentiated extreme but not neutral members

**Effect sizes:**

- No standardized effect sizes reported for Study 1 (chi-square tests from multilevel logistic regression only); no Cohen's d, r, or β values reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (alien group members) [social] |
| Source content | outcome (cooperation/defection; +1/-1 points) [non-social] |
| Target type | other (individual alien group members) / group (alien social groups) [social] |
| Target content | state (mental state; cooperativeness/character trait) + stimulus (category membership) [social] |

## Algorithmic level

**Winning model:** SUSTAIN (6 params: r, β, d, τ, η, initial attention weight)

**Family:** connectionist or network learning

**Family, as the paper names it (from the paper):** Network model of category learning (SUSTAIN — Supervised and Unsupervised STratified Adaptive Incremental Network)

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
- Note: Mean fitted values reported in Supplemental Table 2 (not accessible). [S] social parameter: initial attention weight (governs relative attention to group vs. identity dimensions)

**Social parameter(s):** Initial attention weight — controls whether the model attends more to group membership (skin color) vs. individual identity dimensions when forming category representations.

**Social parameter, fitted value:** Initial attention weight

### Model comparison

- [{"name": "SUSTAIN", "family": "Network category learning model", "n_params": 6, "metric": "log likelihood (MLE)"}]
- Note: Only one model tested (SUSTAIN). No model comparison performed.

**Comparison metric:** Log likelihood (MLE); no model comparison across different models was performed.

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

**Sample size:** N = 77 (after exclusions from 97 recruited; Amazon Mechanical Turk; exclusion criteria: latency <150ms on >15% trials, latency >5000ms on >15% trials, same response on >85% trials)

**Publication type:** peer-reviewed journal

**Preregistered:** No

**Role of modeling:** outcome / biomarker (Participants in the approach-contingent/partial-feedback condition formed more categorical (group-based) and fewer person-based clusters than full-feedback participants, an effect strongest among those higher in symbolic racism / lower internal motivation to control prejudice.)

**Code / repository:** [https://osf.io/uj9e7/](https://osf.io/uj9e7/)

**Limitations (from the paper):**

- Authors report: "These studies were not preregistered"
- conducted on US-based online participants
- artificial social groups limit generalizability to real-world categories
- design choices (salience of individuating vs. group features, within/between-group variation) may have influenced mean individuation levels
- only examined helping/harming behaviors, not other social dimensions
- generalizability to non-WEIRD populations not assessed.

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

Study ID `a549906e29a2f9bf5_s1` · [Open this study on the review website](../index.html#paper/allidina2025a)
