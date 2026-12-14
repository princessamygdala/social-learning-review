# Patil et al. (2020), Study 4 of 4

**Reasoning supports utilitarian resolutions to moral dilemmas across diverse measures**

Patil, I., Zucchelli, M. M., Kool, W., Campbell, S., Fornasier, F., Calo, M., Silani, G., Cikara, M., & Cushman, F. (2020). Reasoning supports utilitarian resolutions to moral dilemmas across diverse measures. *Journal of Personality and Social Psychology*. Advance online publication. http://dx.doi.org/10.1037/pspp0000281

2020 · peer-reviewed journal · [DOI: 10.1037/pspp0000281](https://doi.org/10.1037/pspp0000281) · [code/repository](https://github.com/wkool/shockgames)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: [Study 1](patil2020a.md) · [Study 2](patil2020b.md) · [Study 3](patil2020c.md) · Study 4

Tags: code available, behavioral · neural, Healthy adults, Psychology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Recasting the sequential decision task as a series of harms to others left its relation to utilitarian judgment intact, which supports the view that the relevant ability is general planning rather than a specifically moral form of reasoning. Results are reported pooled across task versions, so this version cannot be evaluated on its own.

**Research question (LLM generated):** Whether the association between planful, model-based control and utilitarian moral judgment holds when the sequential task itself involves causing pain to other people.

**Study focus (LLM generated):** Model-based versus model-free control in a MORALLY framed two-step task (Daw paradigm) in which choices deliver painful shocks to others, related to utilitarian versus deontological inclinations

**Task description:** Participants completed the Daw et al. (2011) two-step task embedded in the same moral cover story, choosing between doors that transitioned probabilistically to rooms with buttons administering hypothetical painful shocks of varying intensity to others, with drifting outcome magnitudes. They were recontacted months later for the 20-item process-dissociation moral-dilemma battery.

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

**Topic (LLM generated):** Learning strategies, modalities and selection; Affective, moral and prosocial learning; Strategy arbitration and selection; Moral learning; Harm and harm avoidance [medium confidence]

**Agent goal:**

- Prediction: Predicting which room a chosen door will lead to under 0.7/0.3 probabilistic transitions, and the drifting shock intensity associated with each button.
- Evaluation: Judging the acceptability of harmful actions in the 20-item process-dissociation battery, and weighing the magnitude of pain inflicted across options in the task.
- Action / policy: Choosing doors and then buttons so as to minimize the hypothetical pain administered to others.
- Simulation / planning: Planning first-stage door choices over the probabilistic transition model to reach rooms that minimize harm, the model-based signature indexed by w.

**Partner type:** none (Hypothetical shock recipients represented by face images; no real or scripted interaction partner and no shocks actually delivered.)

**Setting:** online

**Stimuli:** Text-based hypothetical moral dilemma vignettes (13-30 items), self-report questionnaires, two-step RL tasks (space travel and shock versions)

**Keywords:** reasoning, dual-process model, utilitarianism, process dissociation, moral dilemmas

### Main results and effect sizes

- This study embedded the Daw et al. two-step task in the same moral cover story (n = 142, the smallest of the four samples), with second-stage buttons delivering shocks whose probability drifted between 0.25 and 0.75
- The model-based weighting parameter did not predict the utilitarian process-dissociation parameter at all (beta = -0.02, t(140) = -0.16, p = 0.858)
- It did predict a lower deontological parameter (beta = -0.17, t(140) = -2.1, p = 0.038), the only significant deontological association outside the Kool nonmoral variant and one that runs against the paper's overall meta-analytic conclusion that reasoning measures are unrelated to harm aversion
- Taken with the other three variants, the pattern is that model-based control relates to utilitarian moral judgment only modestly and only in some task contexts, which the authors treat as a starting point for future work rather than a settled result

**Effect sizes:**

- beta = -0.02, t(140) = -0.16, p = 0.858; beta = -0.17, t(140) = -2.1, p = 0.038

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

**Sample size:** N = 142 MTurk workers (mean age 35.42; 49% female) who had previously completed this two-step variant for the authors and responded to the follow-up.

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
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- eligibility_flag: HIGH confidence -- paper clearly does not involve computational modeling of social learning
- All algorithmic-level fields marked N/A: HIGH confidence -- the RL model is used only as a measurement tool, not as a model of the social learning process

---

Study ID `ac3893746e8a09725_s4` · [Open this study on the review website](../index.html#paper/patil2020d)
