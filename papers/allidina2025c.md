# Allidina et al. (2025), Study 3 of 3

**Experience shapes the granularity of social perception: Computational insights into individual and group-based representations**

Allidina, S., Mack, M. L., & Cunningham, W. A. (2025). Experience shapes the granularity of social perception: Computational insights into individual and group-based representations. *Journal of Experimental Psychology: General*, *154*(8), 2257–2271. https://doi.org/10.1037/xge0001770

2025 · peer-reviewed journal · [DOI: 10.1037/xge0001770](https://doi.org/10.1037/xge0001770) · [code/repository](https://osf.io/uj9e7/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](allidina2025a.md) · [Study 2](allidina2025b.md) · Study 3

Tags: code available, online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** When information arrived only if a participant chose to interact, learning about a group with bad members stayed at the category level and did not break down into representations of individuals, whereas seeing outcomes regardless of choice supported individuated learning. Avoidance is self-sustaining because it withholds the very evidence that would refine a negative group impression, and this effect was more pronounced in participants scoring higher on prejudice measures.

**Research question (LLM generated):** Whether learning about members of a group as individuals rather than as a category depends on being able to observe them without choosing to approach them.

**Study focus (LLM generated):** Social categorization learning — how feedback structure (approach-contingent vs. full feedback) and individual differences in prejudice interact to shape the formation of group-based vs. individuated social representations.

**Task description:** Participants learned about two groups of alien people (6 per group) who could help or harm them, with cooperation rates varying within and between groups. Participants were randomly assigned to partial feedback (approach-contingent: information only if they chose to interact) or full feedback (outcome revealed regardless of choice). After the task, they rated aliens' cooperativeness and completed prejudice/personality questionnaires.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (alien group members); cooperation/defection outcome feedback (real monetary consequences); approach-contingent vs. full feedback manipulation |
| Target (learns about) | Other (individual aliens) and group (alien social groups); cooperativeness traits and category membership |
| f, model | connectionist or network learning |
| θ, parameters | η, d, initial attention (β, τ, r fixed to group-level values) |
| θ, social parameter | initial attention |
| Y, fit to | choice behavior (trial-by-trial approach/avoid decisions) |

## Computational level

**Players:** Single agent (participant), multi-target (12 aliens across 2 groups; 6 per group with varying cooperation rates)

**Agent constellation:** Group (Focal study with 12 aliens across 2 groups (6 per group), one-at-a-time encounters under partial vs. full feedback conditions; same Group rationale as Studies 1-2 (multi-target population, no network/hierarchy structure).)

**Topic (LLM generated):** Groups, identity and social structure; Mentalizing and social inference; Learning strategies, modalities and selection; Group attributes and stereotypes; Intergroup impression formation; Prejudice and intergroup bias; Trait and impression learning; Active versus passive learning

**Agent goal:**

- Prediction: Predicting whether each alien will help (give a point) or harm (take a point) if interacted with.
- Inference: Inferring each alien's cooperation rate and each group's average cooperativeness, and the representational grain (2 group clusters versus up to 12 person clusters) that supports those judgments.
- Evaluation: Assigning positive or negative valence to clusters, which drives the interact-versus-avoid decision and the post-task 0-100 cooperativeness ratings.

**Partner type:** artificial (Twelve computer-generated alien avatars (six per group); half of each group neutral at p(cooperate)=0.5, the other half very good (0.8) or very bad (0.2) depending on group.)

**Setting:** online

**Stimuli:** Alien faces with distinctive features, varying in skin color (green/blue = group membership) and individual identity; binary feedback (+1/-1 points translating to real money); questionnaires (Symbolic Racism Scale, Internal/External Motivation to Respond Without Prejudice, Social Justice Scale, Need for Closure)

**Keywords:** social categorization, individuation, approach-contingent feedback, stereotypes, computational modeling

### Main results and effect sizes

- Main Results:
- Participants differentiated good and bad groups (main effect of group: χ² = 463.88, p < .001) and showed sensitivity to within-group variation (group × alien type: χ² = 381.38, p < .001)
- Four-way interaction of group × alien type × trial number × feedback condition (χ² = 5.13, p = .024): full feedback participants better learned within-group variation by end of task
- Three-way interaction of group × alien type × feedback condition on person-based clusters (b = 0.028, SE = 0.012, t = 2.27, p = .024): partial feedback participants formed fewer person-based clusters for the bad group
- Partial feedback: good–bad contrast for extreme aliens: b = 0.63, SE = 0.088, t = 7.22, p < .001; for neutral aliens: b = 0.39, SE = 0.088, t = 4.47, p < .001
- Full feedback: no significant good–bad differences in person-based clusters
- Symbolic racism × feedback condition interaction on person-based clusters (b = 0.14, SE = 0.064, t = 2.15, p = .032): higher racism predicted fewer person-based clusters in partial feedback only
- Internal motivation × condition interaction (b = −0.077, SE = 0.035, t = −2.20, p = .029): lower internal motivation predicted fewer person-based clusters in partial feedback
- Social justice orientation × group × alien type × condition four-way interaction (b = −0.033, SE = 0.014, t = −2.27, p = .024)
- Need for closure: suggestive main effect (b = −0.15, SE = 0.08, t = −1.89, p = .06), no interaction with condition
- Cluster-rating relationship: three-way interaction of group × alien type × person clusters on cooperativeness ratings (χ² = 10.08, p = .006)

**Effect sizes:**

- Unstandardized regression coefficients reported (b values as listed above). No standardized effect sizes (Cohen's d, r², η²) reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (alien group members) [social] |
| Source content | outcome (cooperation/defection; +1/-1 points with real monetary bonus) [non-social] |
| Target type | other (individual alien group members) / group (alien social groups) [social] |
| Target content | state (mental state; cooperativeness/character trait) + stimulus (category membership) [social] |

## Algorithmic level

**Winning model:** SUSTAIN (3 individually fit params: η, d, initial attention; 3 group-level fixed params: β, τ, r)

**Family:** connectionist or network learning

**Family, as the paper names it (from the paper):** Network model of category learning (SUSTAIN)

**Class:** Category learning / cluster-based representation formation

**MB / MF / Bayesian:** N/A

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- r: attentional weighting parameter [fixed to group value]
- β: cluster competition parameter [fixed to group value]
- d: decisional consistency parameter [individually fit]
- τ: threshold for creating a new cluster [fixed to group value]
- η: learning rate for cluster, attention weight, and connection weight updating [individually fit]
- initial attention [S]: initial attention to group vs. identity dimensions [individually fit]
- Mean fitted values in Supplemental Table 2 (not accessible)
- Average clusters formed: 7.92 total (0.96 group-based, 6.85 person-based, 0.12 neither)

**Social parameter(s):** Initial attention weight [S] — controls relative attention to group membership (skin color) vs. individual identity dimensions; this is the key social parameter as it governs whether the model represents targets by group or by individual features.

**Social parameter, fitted value:** initial attention

### Model comparison

- [{"name": "SUSTAIN", "family": "Network category learning model", "n_params": 6, "metric": "log likelihood (MLE)"}]
- Note: Only one model tested. In Study 3, β, τ, and r were fixed to group-level estimates from an initial fit to aid parameter recovery
- η, d, and initial attention were fit per participant.

**Comparison metric:** Log likelihood (MLE); no model comparison across different model architectures.

**Fitting method:** individual-level-fit (3 params per person; 3 params fixed at group level from initial fit)

**Fitted data:** choice behavior (trial-by-trial approach/avoid decisions)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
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

**Sample size:** N = 382 (after exclusions from 399 recruited via Prolific; 5 excluded for fast latency, 9 for slow latency, 3 for same response on >85% trials)

**Publication type:** peer-reviewed journal

**Preregistered:** No

**Role of modeling:** outcome / biomarker (Participants in the approach-contingent/partial-feedback condition formed more categorical (group-based) and fewer person-based clusters than full-feedback participants, an effect strongest among those higher in symbolic racism / lower internal motivation to control prejudice.)

**Code / repository:** [https://osf.io/uj9e7/](https://osf.io/uj9e7/)

**Limitations (from the paper):**

- These studies were not preregistered"
- conducted on US-based online participants (Prolific/MTurk)
- generalizability to non-WEIRD populations not assessed
- artificial social groups — "the increased complexity of motivations surrounding real social groups could result in altered category representations"
- only examined helping/harming behaviors
- design choices about relative salience of features and within/between-group variation likely influenced mean individuation
- prejudice effects "should be considered preliminary and replicated in future work"
- unclear whether effects reflect general category-based processing or race-specific processing.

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

Study ID `a549906e29a2f9bf5_s3` · [Open this study on the review website](../index.html#paper/allidina2025c)
