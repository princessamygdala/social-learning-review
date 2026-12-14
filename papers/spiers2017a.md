# Spiers et al. (2017)

**Anterior temporal lobe tracks the formation of prejudice**

Spiers, H. J., Love, B. C., Le Pelley, M. E., Gibb, C. E., & Murphy, R. A. (2017). Anterior temporal lobe tracks the formation of prejudice. *Journal of Cognitive Neuroscience, 29*(3), 530–544. doi:10.1162/jocn_a_01056

2017 · peer-reviewed journal · [DOI: 10.1162/jocn_a_01056](https://doi.org/10.1162/jocn_a_01056)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Unfavorable attitudes toward smaller groups formed even though the groups behaved equivalently, because negative information was absorbed much faster than positive information and each encounter with a rarer group carried proportionally more weight. Anterior temporal cortex tracked the evolving group valence and prefrontal regions tracked errors in predicting negative behavior, placing stereotype formation within general value learning machinery.

**Research question (LLM generated):** Whether negative attitudes toward a minority group can arise from ordinary associative learning about group members' behavior, and what tracks the developing attitude in the brain.

**Study focus (LLM generated):** Prejudice learning / illusory correlation learning — learning the valence of novel social groups (majority vs. minority) via associative learning of group-behavior pairings.

**Task description:** Participants read sentences describing valenced behaviors performed by members of four fictitious social groups (2 majority, 2 minority; 2 positive, 2 negative valence) and intermittently rated how positive or negative they perceived each group. Majority groups were encountered twice as frequently as minority groups, with matched valence proportions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (group members); valenced behavioral descriptions |
| Target (learns about) | Group (fictitious social groups); group valence / prejudicial attitudes |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_neg (learning rate, negative groups), alpha_pos (learning rate, positive groups) |
| θ, social parameter | alpha_neg |
| Y, fit to | Self-report ratings (valence ratings of groups after each block) |

## Computational level

**Players:** Single agent (participant), multi-target (4 fictitious social groups: 2 majority, 2 minority)

**Agent constellation:** Group [medium confidence] (Participant learns valence of 4 fictitious social groups (2 majority, 2 minority) from behavior-description sentences about group members, encountering multiple groups with varying frequency; no explicit network/graph and majority/minority reflects encounter frequency rather than a rank/status hierarchy, so coded as Group rather than Social structure/hierarchy.)

**Topic (LLM generated):** Groups, identity and social structure; Group attributes and stereotypes; Prejudice and intergroup bias

**Agent goal:**

- Prediction: Predicting the valence of the behavior a member of a given group will be described as performing; deviations from the group's running average valence enter the model as prediction errors.
- Evaluation: Evaluating how positive or negative each of the four groups is, rated at the end of each block on a -10 (strongly dislike) to +10 (strongly like) scale.

**Partner type:** none (No social counterpart: stimuli were written sentences describing behaviors of members of fictitious groups with nonsense names (e.g. Hezlatts, Pellums).)

**Setting:** lab

**Stimuli:** Fictitious group names (e.g., "Hezlatts"), sentences describing valenced behaviors, Likert-type valence rating scale (-10 to +10)

### Main results and effect sizes

- Main Results:
- Participants learned to differentiate positive vs. negative groups: main effect of Valence (F(1,17) = 17.276, eta_p^2 = 0.504)
- Majority groups received more extreme ratings than minority groups: main effect of Group size (F(1,17) = 4.744, eta_p^2 = 0.218)
- Valence x Group size interaction (F(1,17) = 4.934, eta_p^2 = 0.225)
- Three-way interaction Blocks x Valence x Group size (F(4,68) = 2.738, eta_p^2 = 0.139)
- RW model fit to behavioral ratings (r^2 = 0.92)
- Best-fitting learning rate for negative groups ~50x higher than for positive groups (alpha_neg = 0.109, alpha_pos = 0.002)
- Right anterior temporal cortex activity correlated with learned valence across all groups (Z = 4.01, FWER < .05)
- Left anterior temporal cortex activity correlated with learned valence for negative groups (Z = 4.03, FWER < .05)
- Prediction error for negative groups correlated with left lPFC (Z = 5.28), dmPFC (Z = 4.14), right ATL (Z = 4.29) — all FWER < .05
- Minority > majority groups: dmPFC/ACC (Z = 4.82, FWER < .05), right ventral striatum (Z = 4.80, FWER < .05)

**Effect sizes:**

- Main Results:
- Participants learned to differentiate positive vs. negative groups: main effect of Valence (F(1,17) = 17.276, eta_p^2 = 0.504)
- Majority groups received more extreme ratings than minority groups: main effect of Group size (F(1,17) = 4.744, eta_p^2 = 0.218)
- Valence x Group size interaction (F(1,17) = 4.934, eta_p^2 = 0.225)
- Three-way interaction Blocks x Valence x Group size (F(4,68) = 2.738, eta_p^2 = 0.139)
- RW model fit to behavioral ratings (r^2 = 0.92)
- Best-fitting learning rate for negative groups ~50x higher than for positive groups (alpha_neg = 0.109, alpha_pos = 0.002)
- Right anterior temporal cortex activity correlated with learned valence across all groups (Z = 4.01, FWER < .05)
- Left anterior temporal cortex activity correlated with learned valence for negative groups (Z = 4.03, FWER < .05)
- Prediction error for negative groups correlated with left lPFC (Z = 5.28), dmPFC (Z = 4.14), right ATL (Z = 4.29) — all FWER < .05
- Minority > majority groups: dmPFC/ACC (Z = 4.82, FWER < .05), right ventral striatum (Z = 4.80, FWER < .05)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (group members) [social] |
| Source content | action/policy (valenced behavioral descriptions) [social] |
| Target type | group (fictitious social groups) [social] |
| Target content | state (group valence / prejudicial attitude) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner associative model (2 learning rates: alpha_neg = 0.109, alpha_pos = 0.002; one-layer neural network with 4 input units and 2 output units for positive/negative valence)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_neg (learning rate for negative groups) = 0.109
- alpha_pos (learning rate for positive groups) = 0.002
- [S] Both parameters are social insofar as they govern learning about social groups, but there is no separate social vs. non-social parameter distinction in this model.

**Update rule (LLM generated):**

$$
O_j = \Sigma _{i=1}^{m} I_i w_{ij}
$$

**Social term (LLM generated):**

$$
\Delta w_{ij} = \eta _i I_i (T_j - O_j)
$$

**Social parameter(s):** alpha_neg, alpha_pos — learning rates for negative vs. positive social groups, capturing differential speed of prejudice acquisition

**Social parameter, fitted value:** alpha_neg = 0.109

### Model comparison

- [{"name": "RW associative model", "family": "Rescorla-Wagner", "n_params": 2, "metric": "correlation (r^2)"}]
- Note: Only one model is described
- no formal model comparison was conducted.

**Comparison metric:** Correlation between model-predicted valence and participant ratings (r^2 = 0.92). No formal model comparison (only one model tested).

**Fitting method:** Group-level fit (model fit to group-averaged behavioral data; parameters not fit individually)

**Fitted data:** Self-report ratings (valence ratings of groups after each block)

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
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors from RW model: learned valence and prediction error as parametric modulators)

**Analysis type:** Both (ROI analysis with anatomically defined ROIs as primary; whole-brain analysis at uncorrected threshold reported for completeness)

**Contrasts:**

- Learned valence (O_j) parametric modulator > baseline (all groups): R anterior temporal cortex (FWER < .05)
- Learned valence (O_j) parametric modulator > baseline (negative groups): L anterior temporal cortex (FWER < .05)
- Prediction error (T_j - O_j) parametric modulator > baseline (negative groups): L lPFC, dmPFC, R ATL (all FWER < .05)
- Categorical: Negative > Positive groups: R IFG, L IFG, R ACC (FWER < .05)
- Categorical: Minority > Majority groups: dmPFC/ACC, R ventral striatum (FWER < .05)

**Key regions:** VS, striatum, mPFC, dmPFC, lPFC, ACC, aTL

**Regions, atlas parcels of the reported peaks (LLM generated):** dlPFC, dmPFC, ACC, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| R anterior temporal cortex (learned valence, all groups) | 27 | 8 | -35 |
| L anterior temporal cortex (learned valence, negative groups) | -51 | 14 | -23 |
| L inferior frontal gyrus / lPFC (PE, negative groups) | -48 | 32 | 4 |
| L superior frontal gyrus / dmPFC (PE, negative groups) | -6 | 50 | 37 |
| R anterior temporal gyrus (PE, negative groups) | 54 | 14 | -20 |
| R inferior frontal gyrus (negative > positive) | 51 | 23 | 16 |
| L inferior frontal gyrus (negative > positive) | -51 | 20 | 7 |
| R ACC (negative > positive) | 6 | 35 | 28 |
| dmPFC/ACC (minority > majority) | 0 | 23 | 40 |
| R ventral striatum (minority > majority) | 21 | 17 | -2 |

## Study methodology, limitations and future directions

**Study design:** experiment (within-subject manipulation of group frequency (majority vs minority) and behavioral valence (largely positive vs largely negative) for novel social groups)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (20–34)

**Sample size:** N = 18 (22 scanned, 4 excluded for excessive head motion; 11 men, age range 20-34, M = 24.1, SD = 4.3)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (Model was group-level fit to generate trial-by-trial regressors (learned valence O, prediction error) for model-based fMRI; the two fitted learning rates differed by the valence manipulation (negative-group learning rate ~50x the positive-group rate), but parameters were not statistically compared across individuals as a biomarker.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Negative behaviors were less common and less imageable than positive behaviors, confounding valence with these features
- cannot separate familiarity and imageability from valence in stimuli
- cannot determine whether attitudes were affective vs. purely cognitive/conceptual
- cannot dissociate responses involved in updating stored representations from those detecting attitude violations
- future research needed to match absolute valence and familiarity
- explicit report measure limits conclusions about affective commitment

**Future directions (from the paper):**

- Future research separating attitude updating from the surprise of encountering the behavior would be useful to determine if this perspective is valid, as would experimental paradigms that can explore whether the pathway between the anterior temporal pole and medial PFC mediates the updating.
- It would be useful in future research to experimentally manipulate the presence or absence of feedback in social stimuli-based learning tasks to test the hypothesis about striatal prediction error responses.
- It will be useful in future research to determine if, when absolute valence and familiarity of the behaviors are matched, there persists a difference in the learning about the valence of negative and positive groups.
- In future work, it will be important to separate familiarity and imageability from valence in the stimuli used for learning.
- The use of an explicit report measure means we cannot be sure if these attitudes involved an affective commitment or were purely cognitive, so it remains for future research to confirm whether the attitudes formed had an affective component.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `how_model_fit`: MEDIUM confidence — paper states fitting maximized correlation between model predictions and ratings, but unclear whether this was done at group or individual level. Text says "the model's predicted valence judgment" was "linearly transformed to best match (r^2 = .92) the participants' ratings, " suggesting group-level averaging.
- `model_params`: MEDIUM — only two learning rates reported; no temperature/softmax parameter described; model is deterministic mapping to ratings.
- `all_models_tested`: HIGH confidence that only one model was tested, but this is unusual and worth flagging.

---

Study ID `a0285b6780492e31c_s1` · [Open this study on the review website](../index.html#paper/spiers2017a)
