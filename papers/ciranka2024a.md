# Ciranka & Bos (2024)

**Internal uncertainty impacts social information use in risky choice across adolescence**

Ciranka, S., & van den Bos, W. (2024). Internal uncertainty impacts social information use in risky choice across adolescence. *[Journal not explicitly stated in text — appears to be a manuscript/preprint]*. https://arc-git.mpib-berlin.mpg.de/ciranka/developing_marbles/

2024 · preprint · [DOI: 10.1038/s44271-025-00314-6](https://doi.org/10.1038/s44271-025-00314-6) · [code/repository](https://osf.io/nsy69)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, preprint, code available, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Younger participants followed the advisor more, and the degree to which they did so tracked the imprecision of their own beliefs about the lotteries, which also declined with age. Social influence here behaves like a sensible response to internal uncertainty that recedes as individual knowledge sharpens, rather than as a fixed feature of adolescence.

**Research question (LLM generated):** Whether age differences in following other people's risky choices reflect how uncertain adolescents are about their own value estimates rather than a general susceptibility to others.

**Study focus (LLM generated):** Social influence on risky choice; internal (vs. external) uncertainty as the driver of age-related susceptibility to observed peer choices across adolescence

**Task description:** Participants chose between a safe jar (guaranteed 5 points) and a risky jar (variable points at variable probabilities) across 144 trials, with outcome probabilities either described (low external uncertainty) or learned from 9 samples (high external uncertainty). In half of trials, participants observed an advisor's choice (risky or safe) before deciding.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (anonymous advisor); advisor's risky or safe choice recommendation |
| Target (learns about) | World; expected utility / probability of winning from risky lottery |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | ρ, kappa_desc, kappa_exp, psi_risky, psi_safe, τ |
| θ, social parameter | ψ_risky |
| Y, fit to | Choice behavior (binary: risky vs safe jar selection) |

## Computational level

**Players:** Single agent (participant), single advisor (matched to participant's risk preference from prior experiment data); N=166, ages 10–26

**Agent constellation:** Dyadic-observation (Participant observes the pre-recorded choice of a single advisor (matched to their risk preference from a prior experiment's dataset) before or after deciding; the advisor does not respond to the participant or exchange live information.)

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Modulators and contexts of learning; Uncertainty and change; Advice taking; Social cue integration; Individual versus social learning trade-off; Uncertainty and change

**Agent goal:**

- Prediction: Estimating the probability of drawing a blue (winning) marble from the risky jar, either read off the described proportion or inferred from nine observed samples, with an explicit slider estimate in the experience condition.
- Evaluation: Updating the belief about the utility of the risky versus the safe jar after seeing the other's choice, with the size of the update scaling with the participant's internal uncertainty about that utility.
- Action / policy: Choosing the safe jar (5 points for certain) or the risky jar (8/20/50 points at 0.125-0.75 probability) on each of 144 trials.

**Partner type:** human (The displayed choices were real decisions taken by participants of a previous experiment on the same lotteries, selected to be matched to (about 20% riskier than) the participant's own risk preference; identity was otherwise undisclosed to the participant.)

**Setting:** lab

**Stimuli:** Marble jars (blue/red marbles indicating win probabilities), point values (5, 8, 20, 50), advisor choice indicator (risky/safe)

### Main results and effect sizes

- Risky choice increased with higher expected value of risky jar (b = 4.12, CI = [4.00, 4.24], BF > 100)
- Risky choice declined linearly with age (b = -0.68, CI = [-1.11, -0.27], BF > 100)
- Participants chose risky more when advice favored risky jar (b = 0.28, CI = [0.19, 0.37], BF > 100)
- Safe advice was followed more when external uncertainty was high / decisions from experience (b = -0.31, CI = [-0.49, -0.11], BF > 100)
- Internal uncertainty (1/κ) decreased linearly with age in experience condition (b = 0.27, CI = [0.13, 0.41], BF > 100)
- Social sensitivity (ψ_safe) decreased with age (b = -0.15, CI = [-0.19, -0.12], BF > 100)
- Social sensitivity (ψ_risky) decreased with age (b = -0.12, CI = [-0.16, -0.07], BF > 100)
- Susceptibility to social influence (|p − p'|) decreased linearly with age (b = -0.21, CI = [-0.36, -0.07], BF > 100)
- Susceptibility to social influence was greater under higher external uncertainty (b_experience = 0.14, CI = [0.11, 0.17], BF > 100)

**Effect sizes:**

- Bayesian credible intervals and Bayes Factors reported throughout (see above). No frequentist effect sizes (Cohen's d, r, etc.) reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (anonymous advisor) [social] |
| Source content | action/policy (advisor's risky vs safe choice recommendation) [social] |
| Target type | world (lottery outcome probabilities/expected utility) [non-social] |
| Target content | state (probability estimate of drawing a winning marble) [non-social] |

## Algorithmic level

**Winning model:** Bayesian utility model with uncertainty-dependent social updating (Eq 5–7): power utility function (ρ), Beta-distributed internal uncertainty (κ_desc, κ_exp), differential social sensitivity (ψ_risky, ψ_safe), softmax temperature (τ)

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / social influence integration

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- ρ (rho): Power utility exponent; risk aversion when <1, risk-seeking when >1. Decreased with age (b = -0.01, CI = [-0.02, -0.00], BF > 100)
- κ_desc (kappa, description): Internal uncertainty rate parameter for decisions from description. Higher κ = less internal uncertainty. No age differences (b = 0.01, CI = [-0.08, 0.1], BF_null = 16.01)
- κ_exp (kappa, experience): Internal uncertainty rate parameter for decisions from experience. Increased with age (b = 0.27, CI = [0.13, 0.41], BF > 100)
- ψ_risky [S]: Social sensitivity to advice favoring risky jar. Decreased with age (b = -0.12, CI = [-0.16, -0.07], BF > 100)
- ψ_safe [S]: Social sensitivity to advice favoring safe jar. Decreased with age (b = -0.15, CI = [-0.19, -0.12], BF > 100)
- τ (tau): Softmax temperature / choice stochasticity. Decreased with age (b = -0.29, CI = [-0.41, -0.19], BF > 100)

**Update rule (LLM generated):**

$$
p\prime  = (\alpha  + SI_{risk})/(\alpha  + SI_{risk} + \beta  + SI_{safe})
$$

**Social term (LLM generated):**

$$
p\prime  = (\alpha  + SI_{risk}\cdot \psi _{risk})/(\alpha  + SI_{risk}\cdot \psi _{risk} + \beta  + SI_{safe}\cdot \psi _{safe})
$$

**Social parameter(s):** ψ_risky and ψ_safe — social sensitivity parameters modulating the weight of risky vs safe advice on belief updating, orthogonal to the uncertainty-driven susceptibility captured by κ

**Social parameter, fitted value:** ψ_risky

### Model comparison

- The paper describes the full model (Eq 5–7) as having four components, each specifiable as a simpler model. Model recovery analyses in Figure S6 show each component contributes. The specific nested models compared are:
- [{"name": "Full Bayesian utility model (Eq 5-7)", "family": "Bayesian belief updating", "n_params": 6, "metric": "LOOIC"}]
- Simpler nested models described (each removing a component: utility transformation, internal uncertainty, social updating, differential social sensitivity) — exact names/param counts not fully enumerated in main text
- referenced in supplement (Figure S4, S6)

**Comparison metric:** LOOIC (leave-one-out information criterion via approximate leave-one-trial-out cross-validation)

**Fitting method:** Individual-level fit (hierarchical Bayesian with age-group hyperpriors); fitted via Hamiltonian Monte Carlo in Stan (4 chains × 6000 iterations, 2000 warmup)

**Fitted data:** Choice behavior (binary: risky vs safe jar selection)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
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

**Study design:** mixed (external uncertainty (decisions from description vs experience) and social information (none / safe-favoring / risky-favoring), with continuous age as an observational developmental variable)

**Field of study:** Psychology

**Method:** Behavioral (laboratory)

**Population:** healthy adults (10–26)

**Sample size:** N=166 (76 female), ages 10–26 (M = 15.82), German participants from Berlin Dahlem area

**Publication type:** preprint

**Preregistered:** Yes (https://osf.io/nsy69)

**Role of modeling:** mediator / correlate (The Bayesian internal-uncertainty parameter kappa showed a negative linear age trend in the high-uncertainty (experience) condition (older = less internal uncertainty), and this age difference in kappa was proposed to drive the observed age-related decline in susceptibility to social influence; psi and tau also decreased with age.)

**Code / repository:** [https://osf.io/nsy69](https://osf.io/nsy69)

**Limitations (from the paper):**

- Cannot directly observe participants' thoughts about the advisor
- participants may believe advisor has different information in experience condition
- did not manipulate advisor's identity or presence
- results may differ for different advisor identities (peers vs adults)
- susceptibility to social influence may be stronger when adolescents feel observed
- conclusions rely on one cross-sectional laboratory experiment
- cannot determine what kinds of uncertainty exist in real-world environments
- internal uncertainty is likely highly individual in real life

**Future directions (from the paper):**

- Future research should assess participants' beliefs about the advisor's knowledge to further ascertain that susceptibility to social influence is about participants' own internal uncertainty about how to choose rather than participants' beliefs about others' expertise.
- Manipulating an advisor's identity in the task, or using vignettes with different topics, could help to shed light on which sources adolescents rely on most when they want to be surer about whether it is worth it to take a risk or not.
- To identify when young people are particularly susceptible to social influence, researchers or educators need to learn what it is that young people are uncertain about.
- The conclusions here rely on one cross-sectional laboratory experiment
- we cannot say what kinds of uncertainty exist in young people's real-world environments and how these uncertainties change with individual experiences as they develop into adults.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- publication_type (LOW): No journal name in extracted text
- doi (LOW): Not found in extracted text
- all_models_tested (MEDIUM): Full list of nested models only in supplement (Figures S4, S6) which was not available
- effect_size (MEDIUM): Only Bayesian regression coefficients reported; no standardized effect sizes

## Task figure

![Task figure](../task_figures/a057516ab87b79a81.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a057516ab87b79a81_s1` · [Open this study on the review website](../index.html#paper/ciranka2024a)
