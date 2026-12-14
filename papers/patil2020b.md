# Patil et al. (2020), Study 2 of 4

**Reasoning supports utilitarian resolutions to moral dilemmas across diverse measures**

Patil, I., Zucchelli, M. M., Kool, W., Campbell, S., Fornasier, F., Calo, M., Silani, G., Cikara, M., & Cushman, F. (2020). Reasoning supports utilitarian resolutions to moral dilemmas across diverse measures. *Journal of Personality and Social Psychology*. Advance online publication. http://dx.doi.org/10.1037/pspp0000281

2020 · peer-reviewed journal · [DOI: 10.1037/pspp0000281](https://doi.org/10.1037/pspp0000281) · [code/repository](https://github.com/wkool/shockgames)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: [Study 1](patil2020a.md) · Study 2 · [Study 3](patil2020c.md) · [Study 4](patil2020d.md)

Tags: code available, behavioral · neural, Healthy adults, Psychology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The association between planful control and acceptance of harm for a greater good is not an artifact of one particular implementation of the sequential task. Deontological inclinations again showed no relation, reinforcing that the two moral tendencies are not opposite ends of a single deliberation dimension.

**Research question (LLM generated):** Whether the link between model-based control and utilitarian judgment holds using a version of the two-step task designed to isolate planning more cleanly.

**Study focus (LLM generated):** Model-based versus model-free control (two-step task, Kool paradigm, nonmoral framing) as a behavioral index of deliberative reasoning, related to utilitarian versus deontological inclinations

**Task description:** Participants completed the Kool et al. (2016) version of the two-step task in the space-travel cover story, in which each trial begins in one of two states with deterministic transitions and a temporarily amplified reward, before being recontacted months later to complete the 20-item process-dissociation moral-dilemma battery.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | N/A -- no learning paradigm |
| Target (learns about) | N/A -- no learning paradigm |
| f, model | hybrid model-based and model-free |
| θ, parameters | w (model-based weight) plus the remaining hybrid-model parameters not enumerated in the main text |
| Y, fit to | N/A |

## Computational level

**Players:** Single agent (participant), no interactive social partner. Moral dilemmas involve hypothetical agents only.

**Agent constellation:** Individual

**Topic (LLM generated):** Learning strategies, modalities and selection; Affective, moral and prosocial learning; Strategy arbitration and selection; Moral learning [medium confidence]

**Agent goal:**

- Prediction: Predicting the current reward value of each alien under drifting reward magnitudes in the Kool variant, where transitions are deterministic.
- Evaluation: Judging acceptability of harmful actions across 10 congruent and 10 incongruent dilemmas to yield utilitarian and deontological process-dissociation parameters.
- Action / policy: Selecting first-stage and second-stage options to maximize accumulated treasure.
- Simulation / planning: Deciding whether to pay the cost of switching start states by planning over the known deterministic task structure, the model-based signature indexed by w.

**Partner type:** none (No social counterpart; nonmoral space-travel cover story with aliens as reward sources, and hypothetical third parties in the dilemmas.)

**Setting:** online

**Stimuli:** Text-based hypothetical moral dilemma vignettes (13-30 items), self-report questionnaires, two-step RL tasks (space travel and shock versions)

**Keywords:** reasoning, dual-process model, utilitarianism, process dissociation, moral dilemmas

### Main results and effect sizes

- This study used the Kool et al. two-step task in its nonmoral, space-travel framing (n = 376, the largest of the four samples), in which transitions are deterministic and second-stage rewards are scalar values drifting between 0 and 3, a structure designed to give model-based control a genuine performance advantage
- This was the only one of the four two-step variants to show significant associations in both directions: a higher model-based weighting parameter w predicted a higher utilitarian process-dissociation parameter (beta = 0.14, t(374) = 2.7, p = 0.007) and a lower deontological parameter (beta = -0.11, t(374) = -2.09, p = 0.037)
- The deontological association is notable because no other reasoning measure in the whole paper predicted that parameter, and the meta-analytic summary for the deontological parameter was null (beta = 0.02, z = 0.67, p = 0.502)
- The contrast with the Daw variants is the paper's evidence that the strength of the reasoning-utilitarianism association is sensitive to the ecological context of the task

**Effect sizes:**

- beta = 0.14, t(374) = 2.7, p = 0.007; beta = -0.11, t(374) = -2.09, p = 0.037; beta = 0.02, z = 0.67, p = 0.502

### Source and target

- N/A -- No social learning occurs. Participants make moral judgments on dilemmas
- there is no learning from social information or learning about social entities over time.

## Algorithmic level

**Winning model:** Dual-system (hybrid model-based / model-free) RL model; individual weighting parameter w. Single a priori model, no model comparison reported.

**Family:** hybrid model-based and model-free

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- N/A (The *w* parameter from the two-step task is used as a predictor variable, not as a model of the moral judgment process itself.)

### Model comparison

N/A -- The paper does not compare computational models of social learning. The RL two-step task model fitting is incidental (used to derive the *w* parameter as a covariate).

**Fitted data:** N/A

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | not scored |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | not scored |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | not scored |
| 8. Validate the winning model | not scored |
| 9. Analyze the winning model | not scored |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** Structural MRI cortical thickness analysis (GLM on vertex-specific cortical thickness; NOT functional MRI)

**Analysis type:** whole-brain

**Contrasts:**

- Cortical thickness ~ utilitarian moral judgment score (positive: greater CT associated with increased utilitarian choices
- negative: greater CT associated with reduced utilitarian choices). Whole-brain analysis, FWE-corrected at cluster level (p < 0.05), cluster-forming threshold p < 0.0001, k = 10.

**Key regions:** Right middle frontal gyrus (right dlPFC): cortical thickness positively associated with utilitarian moral judgment.

**Regions, atlas parcels of the reported peaks (LLM generated):** dlPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| right middle frontal gyrus (dlPFC) | 30 | 17 | 46 |

## Study methodology, limitations and future directions

**Field of study:** Psychology, Neuroscience

**Method:** behavioral

**Population:** healthy adults (18–35)

**Sample size:** N = 454 MTurk workers (mean age 37.22; 57% female) who had previously completed this two-step variant for the authors and responded to the follow-up.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** [https://github.com/wkool/shockgames](https://github.com/wkool/shockgames)

**Limitations (from the paper):**

- A notable limitation of this study is that, despite using several diverse measures of reasoning, we are not well-powered to determine whether some show greater relationships to utilitarian moral judgment than others"
- "the precise mechanistic pathway that connects reasoning to utilitarianism remains unclear"
- "the present studies are purely correlational in nature and cannot speak about a causal relationship between these two variables

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: not coded; context: partly |
| Algorithmic | general; source |
| Neural | shared |

## Fields flagged low or medium confidence

- eligibility_flag: HIGH confidence -- paper clearly does not involve computational modeling of social learning
- All algorithmic-level fields marked N/A: HIGH confidence -- the RL model is used only as a measurement tool, not as a model of the social learning process

---

Study ID `ac3893746e8a09725_s2` · [Open this study on the review website](../index.html#paper/patil2020b)
