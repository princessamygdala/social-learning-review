# Story et al. (2024)

**A social inference model of idealization and devaluation**

Story, G. W., Smith, R., Moutoussis, M., Berwian, I. M., Nolte, T., Bilek, E., Siegel, J. Z., & Dolan, R. J. (2024). A social inference model of idealization and devaluation. *Psychological Review*, *131*(3), 749--780. https://doi.org/10.1037/rev0000430

2024 · peer-reviewed journal · [DOI: 10.1037/rev0000430](https://doi.org/10.1037/rev0000430)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** All-good or all-bad impressions of others need not require a special defensive process: they follow from normal belief updating when the priors themselves are split into good and bad types rather than graded. Most people hold this split with a benign tilt toward the good possibility, whereas in borderline personality disorder the split is stronger and the two poles are weighted more evenly, which gives a mechanistic reading of unstable impressions of others.

**Research question (LLM generated):** Whether idealizing and devaluing other people's moral character can be explained as ordinary inference carried out under dichotomous prior beliefs, and whether such priors are more pronounced in borderline personality disorder.

**Study focus (LLM generated):** Trait inference / moral impression formation -- splitting (dichotomous thinking), idealization and devaluation of others' moral character, with application to borderline personality disorder (BPD).

**Task description:** Participants observed choices made by two simulated agents ("Deciders") who selected between options involving money for themselves and electric shocks for a third party. After each prediction and every three observations, participants rated each agent's moral character and their uncertainty about that impression.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other's moral choices (observed agent's decisions between money and shocks) |
| Target (learns about) | Other's moral disposition / harm aversion (character trait) |
| f, model | hidden Markov or change-point model |
| θ, parameters | π_o1, π_s1, ψ_Bad, ψ_Split, ψ_Ext |
| θ, social parameter | $\psi_{Split}$ |
| Y, fit to | self-report ratings (moral character ratings, discretized into 11 bins) |

## Computational level

**Players:** Single agent (participant), multi-target (2 simulated agents: 1 "bad, " 1 "good")

**Agent constellation:** Dyadic-observation [medium confidence] (Participants passively observe choices made by two simulated agents ('Deciders', one 'bad' and one 'good') and periodically rate each agent's moral character; no live exchange occurs (agents do not respond to the observer). Coded as Group because more than one target agent is tracked, though this is a small-scale case that could also be seen as two parallel dyadic-observation relationships rather than a true crowd/group exposure.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Moral learning; Harm and harm avoidance; Trait and impression learning

**Agent goal:**

- Prediction: Predicting which of the two money-versus-shock options each Decider will choose on the next trial.
- Inference: Inferring each agent's latent moral character (harm aversion kappa, and the latent 'all good'/'all bad' categorical state), including whether counter-evidence should be attributed to the agent or to unfavorable external circumstances.

**Partner type:** artificial (Two simulated agents ('Decider A' and 'Decider B') programmed to choose according to a fixed harm-aversion parameter (bad agent kappa = 0.3, good agent kappa = 0.7).)

**Setting:** lab

**Stimuli:** Binary choice options (money vs. shocks trade-offs), text-based feedback (correct/incorrect predictions), moral character rating scales (0--100)

**Keywords:** splitting, polarization, computational psychiatry, social inference, borderline personality disorder

### Main results and effect sizes

- Main Results:
- Split-HMM (Model 3: Bad + Integrated + Good priors) outperformed Integrated-only model (mean $\Delta$BIC = 18.0; mean log LR = 12.5; $\chi^2$(2) = 25.0, p < .0001)
- Split-HMM outperformed split-only model (mean $\Delta$BIC = 135; mean log LR = 71.1; $\chi^2$(2) = 142.1, p < .0001)
- Split-HMM outperformed HGF model in accounting for moral character ratings (total $\Delta$BIC = 1827, mean $\Delta$BIC = 12.6)
- McFadden's pseudo-\$R^2\$ = 0.22 for best-fitting Split-HMM
- $\psi_{Bad}$ significantly greater in BPD than non-BPD (t(120) = 2.14, p = .034)
- $\psi_{Split}$ significantly greater in BPD than non-BPD (t(120) = 2.34, p = .021)
- Non-BPD $\psi_{Bad}$ significantly < 0.5 (mean = 0.30, t(101) = -6.10, p < .0001), indicating positive bias
- BPD $\psi_{Bad}$ not different from 0.5 (mean = 0.47, t(101) = -0.40, p = .69), indicating symmetric splitting
- KS test: prior ratings differ between BPD and non-BPD (p = .038, KS = 0.24)
- Agent x Group interaction on learning rate: t(241) = -3.59, p = .0004
- Main effect of agent on learning rate: t(241) = 11.8, p < .0001
- Parameter recovery: Pearson r = 0.64 ($\psi_{Bad}$) and 0.74 ($\psi_{Split}$)

**Effect sizes:**

- Main Results:
- Split-HMM (Model 3: Bad + Integrated + Good priors) outperformed Integrated-only model (mean $\Delta$BIC = 18.0; mean log LR = 12.5; $\chi^2$(2) = 25.0, p < .0001)
- Split-HMM outperformed split-only model (mean $\Delta$BIC = 135; mean log LR = 71.1; $\chi^2$(2) = 142.1, p < .0001)
- Split-HMM outperformed HGF model in accounting for moral character ratings (total $\Delta$BIC = 1827, mean $\Delta$BIC = 12.6)
- McFadden's pseudo-\$R^2\$ = 0.22 for best-fitting Split-HMM
- $\psi_{Bad}$ significantly greater in BPD than non-BPD (t(120) = 2.14, p = .034)
- $\psi_{Split}$ significantly greater in BPD than non-BPD (t(120) = 2.34, p = .021)
- Non-BPD $\psi_{Bad}$ significantly < 0.5 (mean = 0.30, t(101) = -6.10, p < .0001), indicating positive bias
- BPD $\psi_{Bad}$ not different from 0.5 (mean = 0.47, t(101) = -0.40, p = .69), indicating symmetric splitting
- KS test: prior ratings differ between BPD and non-BPD (p = .038, KS = 0.24)
- Agent x Group interaction on learning rate: t(241) = -3.59, p = .0004
- Main effect of agent on learning rate: t(241) = 11.8, p < .0001
- Parameter recovery: Pearson r = 0.64 ($\psi_{Bad}$) and 0.74 ($\psi_{Split}$)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (observed agent / "Decider") [social] |
| Source content | action/policy (moral choices -- acceptance of money in exchange for shocks to a third party) [social] |
| Target type | other (observed agent) [social] |
| Target content | state (mental state; moral disposition / harm aversion trait) [social] |

## Algorithmic level

**Winning model:** Split-HMM (hierarchical hidden Markov model with Bad, Integrated, and Good dispositional priors; 5 free params: $\pi_{o1}$, $\pi_{s1}$, $\psi_{Bad}$, $\psi_{Split}$, $\psi_{Ext}$)

**Family:** hidden Markov or change-point model

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / social inference

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- $\pi_{o1}$: Likelihood precision for behavior (first-level); free parameter
- $\pi_{o2}$: Likelihood precision for context cues; fixed (set to 0.001 in fitting since no external cues in experiment)
- $\pi_{s1}$: Precision of Integrated dispositional prior [S]; free parameter
- $\psi_{Ext}$: Weighting on non-neutral external states in situational prior [S]; free parameter
- $\psi_{Split}$: Weighting on Bad and Good relative to Integrated in person prior [S]; free parameter (bounded 0--1)
- $\psi_{Bad}$: Weighting on Bad relative to Good in person prior [S]; free parameter (bounded 0--1)
- $\eta$: Learning rate for Dirichlet concentration parameters; fixed
- $\omega$: Forgetting rate; fixed  Fitted values reported as group means:
- Non-BPD: $\psi_{Bad}$ mean = 0.30; BPD: $\psi_{Bad}$ mean = 0.47

**Update rule (LLM generated):**

```text
Concentration parameters of the second-level likelihood (dispositional and situational priors): a_{trial+1} = ω a_{trial} + η o_{t=1} ⨂ s_{3, t=1} (Eq. S17); person prior: d_{trial+1} = ω d_{trial} + η s_{3, t=1} (Eq. S18), 'where s_{3, t=1} denotes a posterior belief over person states on the current trial', with fixed ω = 0.75, η = 0.25 when updating d and ω = 0.8, η = 0.2 when updating a; within-trial inference by Bayes' rule P(s|o) = P(s)P(o|s)/P(o) (Eq. S1) over an HMM P(o, s, θ) = P(s_0) P(θ) ∏_{τ=1}^{T} P(o_τ|s_τ) P(s_τ|s_{τ−1}) (Eq. S2) inverted by variational message passing (Supplemental Material, 'Learning: Updating a Generative Model')
```

**Social term (LLM generated):**

```text
Person (dispositional) prior concentration parameters: δ_Bad = ψ_Bad × ψ_Split, δ_Integrated = 1 − ψ_Split, δ_Good = (1 − ψ_Bad) × ψ_Split (Eq. 3 main text, p. 756; Eq. S15), 'ψ_Split and ψ_Bad are subject-specific parameters, bounded between 0 and 1, controlling the prior degree of splitting and its asymmetry'; split dispositional priors P(s_{1, τ=0}|s_{3, t} = Bad) ~ N(s_1; 1, 1/3), P(s_{1, τ=0}|s_{3, t} = Good) ~ N(s_1; 5, 1/3), integrated prior ~ N(s_1; 3, 1/π_s1) (Eqs. S11-S12)
```

**Social parameter(s):** $\psi_{Split}$ (degree of splitting -- propensity to use polarized "all-good"/"all-bad" representations of others' dispositions); $\psi_{Bad}$ (asymmetry of splitting -- relative balance of Bad vs. Good latent priors about others' moral character)

**Social parameter, fitted value:** $\psi_{Split}$

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Split-HMM Model 1 (Integrated only) | Hierarchical HMM | 3 | BIC, LRT |
| Split-HMM Model 2 (Bad + Good only) | Hierarchical HMM | 3 | BIC, LRT |
| Split-HMM Model 3 (Bad + Integrated + Good) | Hierarchical HMM | 5 | BIC, LRT |
| HGF (Hierarchical Gaussian Filter) | HGF / Bayesian continuous | 4 | BIC, LRT |

**Comparison metric:** BIC, likelihood ratio test (LRT, using mean log-likelihood ratio across participants)

**Fitting method:** individual-level-fit (maximum likelihood via bounded optimization, fmincon in MATLAB, single parameter set per participant fitted to both agents)

**Fitted data:** self-report ratings (moral character ratings, discretized into 11 bins)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Study design:** mixed (agent moral behavior (benevolent 'good' vs malevolent 'bad' agents, via programmed harm-aversion) within the task; crossed with observational group factors (BPD vs non-BPD; BPD vs DTC-treated))

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** clinical

**Sample size:** N = 145 (102 non-BPD controls, 20 BPD, 23 BPD + DTC treatment); previously published data from Siegel et al. (2020)

**Publication type:** peer-reviewed journal

**Preregistered:** No (explicitly stated: "This study was not preregistered.")

**Role of modeling:** outcome / biomarker (Best-fit splitting parameters psi_Split and psi_Bad were used as outcomes, both higher in BPD than non-BPD with the DTC group intermediate, and model-derived learning rate/uncertainty differed by good vs bad agent; DTC is a cross-sectional treatment-group comparison, not an administered intervention.)

**Code / repository:** not reported

**Limitations (from the paper):**

- The model leaves open several avenues for further enquiry
- the experimental design was not optimized to test all aspects of the split-HMM
- small number of trials (34) per participant
- between-subjects design for DTC comparison
- splitting modeled along single valence axis rather than multidimensional
- future work needed to examine explicit vs. implicit social inference
- parameter recovery for external attribution and first-level precision parameters was poor since experimental design not optimized for these
- data not publicly available.

**Future directions (from the paper):**

- Future work might examine how such attributional biases influence the stability of idealization and devaluation across environments with varying dynamics.
- Future experimental work might incorporate an external state dimension into the design of a social inference task, to probe associated attributions.
- Key questions for further research are as follows: (a) How are moral impressions revised? (b) In which contexts and along which dimensions does splitting occur? (c) Does splitting serve a defensive function? and (d) How might a split-HMM inform therapeutic interventions?
- A pressing direction for future research is therefore to compare the expression of splitting in implicit social learning paradigms with its manifestation in explicit character judgments.
- Future work might focus on assessing within-participant changes in splitting over the course of treatment, their relationship with symptom scores and functional improvement.
- Further research is needed to examine how individual differences in uncertainty tolerance might relate to splitting within the current modeling framework.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: none |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `ecological_validity`: MEDIUM confidence -- inferred from task design, not explicitly discussed under that label
- `how_model_fit`: HIGH confidence -- explicitly described (MLE, fmincon)
- `model_params` fitted values: MEDIUM -- only group means for $\psi_{Bad}$ reported; individual distributions shown in supplemental Figure S10 but not tabulated

---

Study ID `ab9bdfac589e098a5_s1` · [Open this study on the review website](../index.html#paper/story2024b)
