# Patil et al. (2020), Study 1 of 4

**Reasoning supports utilitarian resolutions to moral dilemmas across diverse measures**

Patil, I., Zucchelli, M. M., Kool, W., Campbell, S., Fornasier, F., Calo, M., Silani, G., Cikara, M., & Cushman, F. (2020). Reasoning supports utilitarian resolutions to moral dilemmas across diverse measures. *Journal of Personality and Social Psychology*. Advance online publication. http://dx.doi.org/10.1037/pspp0000281

2020 · peer-reviewed journal · [DOI: 10.1037/pspp0000281](https://doi.org/10.1037/pspp0000281) · [code/repository](https://github.com/wkool/shockgames)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Studies in this paper: Study 1 · [Study 2](patil2020b.md) · [Study 3](patil2020c.md) · [Study 4](patil2020d.md)

Tags: code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** A general capacity to plan over the consequences of one's actions is associated with willingness to accept harm for a greater good, whereas the tendency to reject harm outright is unrelated to it. Deontological responding therefore does not look like simply the absence of deliberation.

**Research question (LLM generated):** Whether individual differences in planful, model-based control on a nonsocial sequential task predict utilitarian rather than deontological resolutions of moral dilemmas.

**Study focus (LLM generated):** Model-based versus model-free control (two-step task, Daw paradigm, nonmoral framing) as a behavioral index of deliberative reasoning, related to utilitarian versus deontological inclinations measured by process dissociation

**Task description:** Participants completed the Daw et al. (2011) two-step reinforcement-learning task in a space-travel cover story, choosing between spaceships that led probabilistically (0.7/0.3) to one of two planets where aliens delivered treasure with reward probabilities drifting according to a Gaussian random walk. Months later they were recontacted and completed a 20-item process-dissociation moral-dilemma battery (10 congruent, 10 incongruent).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | N/A -- no learning paradigm |
| Target (learns about) | N/A -- no learning paradigm |
| f, model | hybrid model-based and model-free |
| θ, parameters | w (model-based weight) plus the remaining hybrid-model parameters (learning rates, inverse temperatures, eligibility trace, perseveration) not enumerated in the main text |
| Y, fit to | N/A |

## Computational level

**Players:** Single agent (participant), no interactive social partner. Moral dilemmas involve hypothetical agents only.

**Agent constellation:** Individual (Moral dilemma vignettes across all 8 studies involve only hypothetical agents; there is no live social partner or interactive target.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Affective, moral and prosocial learning; Strategy arbitration and selection; Moral learning [medium confidence]

**Agent goal:**

- Prediction: Predicting which second-stage planet a chosen spaceship will lead to (0.7/0.3 common/rare transitions) and how rewarding each alien currently is, given Gaussian random-walk drift in reward probabilities.
- Evaluation: Judging whether a harmful action is acceptable in 10 incongruent and 10 congruent sacrificial dilemmas, yielding separate utilitarian and deontological process-dissociation parameters.
- Action / policy: Choosing between the two first-stage spaceships and the two second-stage aliens to maximize treasure.
- Simulation / planning: Planning first-stage choices over an internal model of the transition structure, the signature of model-based control indexed by the weighting parameter w.

**Partner type:** none (No social counterpart. The two-step task involves spaceships, planets and aliens delivering treasure; the moral dilemmas concern hypothetical third parties.)

**Setting:** online

**Stimuli:** Text-based hypothetical moral dilemma vignettes (13-30 items), self-report questionnaires, two-step RL tasks (space travel and shock versions)

**Keywords:** reasoning, dual-process model, utilitarianism, process dissociation, moral dilemmas

### Main results and effect sizes

- This study used the Daw et al. two-step task in its standard nonmoral, space-travel framing (n = 186), in which each trial begins with a first-stage choice that transitions with 70% or 30% probability to one of two second-stage states whose reward probabilities drift between 0.25 and 0.75
- The model-based weighting parameter w did not predict the utilitarian process-dissociation parameter (beta = 0.07, t(184) = 0.92) nor the deontological parameter (beta = -0.07, t(184) = -0.96), neither reaching significance
- Both estimates nonetheless pointed in the directions the dual-process model predicts, positive for utilitarian and negative for deontological
- Across the four two-step variants and the self-report and behavioral reasoning measures, a random-effects meta-analysis found the summary association with the utilitarian parameter differed from zero (beta = 0.13, 95% CI [0.08, 0.18], z = 5.10) while the association with the deontological parameter did not (beta = 0.02, 95% CI [-0.04, 0.09], z = 0.67, p = 0.502)

**Effect sizes:**

- beta = 0.07, t(184) = 0.92; beta = -0.07, t(184) = -0.96; beta = 0.13, 95% CI [0.08, 0.18], z = 5.10; beta = 0.02, 95% CI [-0.04, 0.09], z = 0.67, p = 0.502

### Source and target

- N/A -- No social learning occurs. Participants make moral judgments on dilemmas
- there is no learning from social information or learning about social entities over time.

## Algorithmic level

**Winning model:** Dual-system (hybrid model-based / model-free) RL model of the two-step task; the reported quantity is the individual weighting parameter w indexing the balance of model-based versus model-free control. No model comparison against alternatives is reported - a single a priori model was fitted.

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

**Key regions:** dlPFC, MFG

**Regions, atlas parcels of the reported peaks (LLM generated):** dlPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| right middle frontal gyrus (dlPFC) | 30 | 17 | 46 |

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychology

**Method:** Behavioral (Studies 1a, 1b, 3a-3e) / structural MRI (Study 2)

**Population:** healthy adults (18–35)

**Sample size:** N = 302 MTurk workers (mean age 35.27; 42% female) who had previously completed this two-step variant for the authors and responded to the follow-up dilemma task.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The two-step RL task yielded a model-based weighting parameter (w) that was correlated across individuals with utilitarian moral judgment/reasoning measures; no manipulation, purely individual-differences correlation.)

**Code / repository:** [https://github.com/wkool/shockgames](https://github.com/wkool/shockgames)

**Limitations (from the paper):**

- A notable limitation of this study is that, despite using several diverse measures of reasoning, we are not well-powered to determine whether some show greater relationships to utilitarian moral judgment than others"
- "the precise mechanistic pathway that connects reasoning to utilitarianism remains unclear"
- "the present studies are purely correlational in nature and cannot speak about a causal relationship between these two variables

**Future directions (from the paper):**

- Future research will benefit from assessing the relationship between different, more specific components of reasoning (problem solving, counterfactual thinking, etc.) and utilitarian preferences.
- The precise mechanistic pathway that connects reasoning to utilitarianism remains unclear... it is possible that better reasoners are also better at down-regulating their emotional response to harm. This is an important avenue to explore in future research.
- Future work can rigorously attempt to use either extraneous load manipulations or neurostimulation techniques to assess causal influence of deliberative reasoning in utilitarian inclinations.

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

Study ID `ac3893746e8a09725_s1` · [Open this study on the review website](../index.html#paper/patil2020a)
