# Bellucci et al. (2025)

**Reduced reliance on partner reciprocity drives lower trust in schizophrenia**

Bellucci, G., Vanes, L., Scaramozzino, F., Furl, N., & Shergill, S. S. (2025). Reduced reliance on partner reciprocity drives lower trust in schizophrenia. medRxiv. https://doi.org/10.1101/2025.11.06.25339661

2025 · preprint · [DOI: 10.1101/2025.11.06.25339661](https://doi.org/10.1101/2025.11.06.25339661)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, fMRI · neural, Clinical or lesion, Psychiatry / Computational psychiatry, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether lower trust in individuals with schizophrenia arises from differences in how they weigh expectations of a partner's trustworthiness when making trust decisions, and whether neural processing of partner reciprocity in reward and social-cognition regions is altered relative to healthy controls.

**Study focus (LLM generated):** Trust learning and reciprocity learning in schizophrenia: how individuals with a schizophrenia diagnosis form and act on beliefs about a partner's benevolence across repeated rounds of an investment game, and the neural basis of the resulting misplaced distrust.

**Task description:** Participants played 20 rounds of a multi-round investment (trust) game in the MRI scanner as the investor, receiving a GBP 10 endowment each round and choosing how much to share with the same trustee; the shared amount was tripled and the trustee then returned some amount, after which both players' earnings were displayed. The trustee was a computer algorithm preprogrammed to behave probabilistically benevolently, rewarding increases in investment with a higher probability of the largest return factor (up to 63%) while decreases in investment carried no penalty.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the trustee partner's trial-by-trial repayments (reciprocity), which are themselves contingent on the participant's own investments |
| Target (learns about) | other; the partner's trustworthiness/benevolence, i.e. the expected proportion of the tripled investment that will be repaid |
| f, model | Bayesian belief updating (generic) |
| θ, parameters | ρ_0 (prior expectation of repayment), τ_positive, τ_negative (expectation weights after positive vs negative reciprocity), χ (choice consistency / inverse temperature) |
| Y, fit to | choice behavior (trial-by-trial investment amounts, 0-10 GBP, over 20 rounds) |

## Computational level

**Players:** Single agent (participant as investor), dyadic (one computer-simulated trustee, same partner for all 20 rounds)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trust and trustworthiness; Reciprocity

**Agent goal:**

- Prediction: Predicting the trustee's repayment on the next trial as a Beta-distributed expectation over repayment proportions conditional on the history of interactions.
- Inference: Inferring the partner's benevolence (trustworthiness) from the sequence of repayments, with prior expectation rho_0 estimated from the data and updated by Bayes' rule.
- Evaluation: Computing action utilities that trade off the potential loss of the investment against the expected repayment, weighted by the willingness-to-trust parameter tau (separately after positive and negative reciprocity).
- Action / policy: Choosing how much of the GBP 10 endowment to invest on each of 20 rounds, including strategic coaxing (raising investment after falling reciprocity), via a softmax over action utilities.

**Partner type:** artificial (The trustee was a computer algorithm preprogrammed to be probabilistically benevolent (probability of the highest return factor rising with increases in investment, up to 63%); the paper shows the other player's initials on screen and labels the trustee 'algorithm' in Fig. 1 but does not state what participants were told about the partner's nature.)

**Setting:** lab

**Stimuli:** Computerized investment-game screens; the other player's initials displayed at trial onset; monetary amounts in GBP shown on a 0-10 horizontal scale for investment, and repayment/earnings amounts for both players at feedback

### Main results and effect sizes

- Individuals with schizophrenia (SZ) trusted less on average than controls (t(76) = -2.61), which in turn produced lower reciprocity from the algorithmic trustee (t(76) = -2.60); first-trial trust did not differ (t(76) = -1.22) but late-trial trust did (t(76) = -3.60)
- Trust increased over time overall (beta_time = 0.14, 95% HDI [0.06, 0.22]) but less so in SZ (beta_group x time = -0.12, 95% HDI [-0.23, -0.01])
- Trust tracked previous reciprocity overall (beta_rec_prev = 0.18, 95% HDI [0.10, 0.26]), less so in SZ (beta_group x rec_prev = -0.13, 95% HDI [-0.24, -0.02]); the increase in reciprocity-sensitivity over time was stronger in controls (beta_group x time x rec_prev = 0.01, 95% HDI [0.00, 0.02])
- SZ showed higher trust variability (t(76) = 2.15) and larger trial-to-trial trust change (t(76) = 2.54), and changed trust more strongly in response to reciprocity change (beta_group x rec = 0.08, 95% HDI [0.06, 0.11])
- Trust increases were triggered by sharper reciprocity decreases (beta_delta_rec = -0.26, 95% HDI [-0.36, -0.16]) and higher previous trust predicted smaller increases (beta_trust_prev = -0.67, 95% HDI [-0.78, -0.56]); the three-way group x delta_rec x trust_prev term differed by group (beta = -0.02, 95% HDI [-0.04, -0.01])
- Only the most recent two-trial reciprocity change predicted trust change (controls beta = -0.24, 95% HDI [-0.27, -0.20]; SZ beta = -0.15, 95% HDI [-0.19, -0.12]), indicating short behavioral dependencies
- Winning model M2 (vulnerability model with separate tau after positive and negative reciprocity); RMSE = 2.9
- Fitted prior expectations did not differ by group (SZ rho_0 = .44, SD = .15; controls rho_0 = .45, SD = .17; t(76) = -0.09) and correlated with first-trial choice (controls r(37) = .71; patients r(37) = .58), i.e. both groups learned/expected partner benevolence similarly at outset
- Willingness to trust (tau) was lower in SZ (beta_group = -0.08, 95% HDI [-0.16, -0.01]); no group difference between tau after positive vs negative reciprocity (beta_group x tau-type = 0.004, 95% HDI [-0.08, 0.08])
- Trend toward lower choice consistency (chi) in SZ (t(70) = -1.84); model-based action utilities lower in SZ (t(76) = -2.94) and lower in variance across the action space (t(76) = -2.32)
- Model-estimated policy changed after positive reciprocity in controls (t(38) = -2.42) but not in SZ (t(38) = -0.48); both groups changed policy after negative reciprocity (controls t(38) = 3.27; SZ t(38) = 2.74)
- Magnitude of trust change correlated negatively with tau: in SZ after both positive (r(37) = -.37) and negative (r(37) = -.41) reciprocity, in controls only after positive (r(37) = -.58; negative r(37) = -.21, n.s.); lower average tau correlated with lower chi (controls r(37) = .34; SZ r(37) = .40)
- Willingness to trust predicted average trust strongly (controls r(37) = .81; SZ r(37) = .90)
- Simulations from fitted parameters reproduced empirical behavior (rho = .91 in SZ, rho = .96 in controls) and reproduced the group x previous-trust interaction (beta = -0.10, 95% HDI [-0.19, -0.01]); model-based expectations tracked true reciprocity (controls r(37) = .74; SZ r(37) = .63)
- Neural: at trust choice, right caudate/putamen greater in controls than SZ; left anterior insula greater in SZ than controls, declining over trials in SZ (beta = -0.32, 95% HDI [-0.59, -0.03]) but flat in controls (beta = -0.08, 89% CI [-0.27, 0.12])
- Expectation violation at reciprocity engaged right DLPFC and left precentral gyrus more in controls than SZ; payoff-modulated feedback activity engaged bilateral putamen more in controls than SZ
- Right putamen showed stronger functional connectivity (PPI) with precuneus in controls than SZ at feedback; the more negative this connectivity, the lower the individual payoff across groups (r = -0.23)

**Effect sizes:**

- Reported as Bayesian regression coefficients with 95% highest density intervals (betas listed in main_result) and Pearson correlations (r = .34 to .96 across analyses; PPI-payoff r = -0.23). Group comparisons are reported ONLY as t statistics (t(76) = -2.61 for average trust; t(76) = 2.15 for trust variability; t(76) = -2.94 for action utilities; t(70) = -1.84 for choice stochasticity) with no Cohen's d, eta-squared or other standardized effect size given anywhere in the paper. Model fit reported as RMSE = 2.9 and BIC (numeric BIC values shown only as bars in Fig. 3B).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the trustee partner) [social] |
| Source content | outcome (the repayment / reciprocity received). NOTE: partly **joint** in that the algorithmic trustee's repayment probabilities are contingent on the participant's own investment history, so the observed outcome is co-produced by both players. [social] |
| Target type | other (the trustee partner) [social] |
| Target content | state (mental state / disposition; the partner's trustworthiness or benevolence, formalized as a beta-distributed belief over the proportion repaid) [social] |

## Algorithmic level

**Winning model:** Vulnerability model M2: Bayesian belief over the trustee's repayment proportion, p(R_t = r_t | D_{t-1}), a beta distribution updated trial by trial by Bayes' rule from the repayment history r_{1:t-1}; action utility u_t(i_t, D_{t-1}) = e_t - (1 - tau) s_t + tau [eta_t * integral_0^1 r_t p_t(r_t | D_{t-1}) dr], i.e. the potential loss of the amount shared traded off against the expectation-weighted gain from repayment; choices drawn from a softmax over utilities, p_t(i_t | D_{t-1}) proportional to exp(chi * u_t(i_t, D_{t-1})). M2 uses TWO weighting parameters, tau_positive and tau_negative, applied after positive vs negative reciprocity. Free parameters: rho_0 (prior expectation), tau_positive, tau_negative, chi (choice consistency/inverse temperature) = 4. CAUTION: the symbols e_t, s_t and eta_t are never explicitly defined in the main text; from Fig. 3A ('the potential loss of trusting (the amount shared)' vs 'the expected repayment') they are most plausibly the round endowment (GBP 10), the amount shared (i_t), and the tripling multiplier applied to the investment. No supplement is available to confirm.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating (conjugate beta distribution over the trustee's repayment proportion, updated by Bayes' rule) combined with a linear trade-off utility function and a softmax choice rule

**Class:** utility-based action selection under uncertainty with a subjective weighting of expectations about another agent (willingness to trust); trust as a vulnerability/benefit trade-off rather than prediction-error learning

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- rho_0 = prior expectation of trustee repayment proportion before the interaction, fitted (SZ mean .44, SD .15; controls mean .45, SD .17) [S]; tau_positive = willingness to trust (weight on expectations of partner reciprocity) after positive reciprocity, bounded [0,1], fitted [S]; tau_negative = willingness to trust after negative reciprocity, bounded [0,1], fitted [S]; chi = choice consistency / inverse temperature of the softmax policy (higher = more deterministic). Group means for tau_positive, tau_negative and chi are shown only as bar plots in Fig. 3C-D and are not given numerically anywhere in the text; the only numeric statement is the group contrast beta_group = -0.08, 95% HDI [-0.16, -0.01].

**Update rule (LLM generated):**

```text
Expectations p(R_t = r_t | 𝒟_{t−1}) take the form of a beta distribution over the trustee's repayment proportion r_t ∈ [0,1], with prior expectations ρ_0 estimated from the data and 'updated trial by trial following Bayes' rule' (Results, 'Computational modeling'; no explicit update equation is written); action utility: u_t(i_t, 𝒟_{t−1}) = e_t − (1 − τ)s_t + τ(η_t ∫_0^1 r_t p_t(r_t | 𝒟_{t−1}) dr); policy: p_t(i_t | 𝒟_{t−1}) ∝ e^{χ u_t(i_t, 𝒟_{t−1})} (Results, 'Computational modeling', p. 10-11 of the medRxiv preprint)
```

**Social term (LLM generated):**

```text
u_t(i_t, 𝒟_{t−1}) = e_t − (1 − τ)s_t + τ(η_t ∫_0^1 r_t p_t(r_t | 𝒟_{t−1}) dr), where τ ∈ [0,1] is the willingness to trust (weight on the expectation of the trustee's repayment vs the vulnerability of the amount shared) and p_t(r_t | 𝒟_{t−1}) is the Bayesian belief about the partner's reciprocity; M2 uses τ_positive and τ_negative after positive vs negative reciprocity (Results, 'Computational modeling')
```

**Social parameter(s):** tau (willingness to trust), split into tau_positive and tau_negative: the weight an individual places on their learned expectations of the partner's reciprocity when choosing how much to invest, traded off against the vulnerability created by sharing. Lower tau means the potential loss of the investment dominates over the learned belief about partner benevolence. rho_0, the prior expectation about the partner's trustworthiness before any interaction, is also a social parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M2 (winning): vulnerability model with two expectation-weighting parameters (tau_positive after positive reciprocity, tau_negative after negative reciprocity) | Bayesian belief updating + trade-off utility + softmax | 4 | BIC |
| vulnerability model, single-tau and other variants (exact specifications not recoverable) | Bayesian belief updating + trade-off utility + softmax |   | BIC |
| inequity-aversion model (Fehr & Schmidt, 1999) | social utility / inequity aversion |   | BIC |
| Bayesian imitator model | Bayesian |   | BIC |

**Comparison metric:** BIC (Bayesian Information Criterion), across seven candidate models in each group separately (Fig. 3B). Additional validation: root-mean-squared error of the winning model (2.9) and correlation between simulated and actual behavior (rho = .91 SZ, .96 controls).

**Fitting method:** individual-level-fit within a hierarchical Bayesian scheme: Approximate Bayesian Computation (ABC) with population Monte Carlo sampling; group-level prior distributions (beta for rho_0 and the tau parameters, normal for the inverse temperature) from which subject-specific parameters were drawn, 100 simulated choice sets per candidate parameter vector, root-mean-squared deviation as the distance function, exponentially decreasing acceptance thresholds, 100 permutations with 1000 particles each

**Fitted data:** choice behavior (trial-by-trial investment amounts, 0-10 GBP, over 20 rounds)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Partial |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) + PPI. GLM1 modeled the five task phases (investment cue, trust, trust choice, reciprocity, feedback). GLM2 added behavioral parametric modulators (invested amount, returned amount, both players' earnings) and model-based parametric modulators (trialwise expectations at investment cue; trialwise action utilities at trust choice; expectation violation and surprise, i.e. negative log likelihood of beliefs, at reciprocity). Second-level: two-sample t-tests for group differences and whole-brain regression on individual tau parameters. A whole-brain psychophysiological interaction used the trust-choice putamen cluster (10 mm sphere) as seed.

**Analysis type:** whole-brain

**Contrasts:**

- HC > SZ at trust choice: right caudate extending to putamen (16, 18, 2)
- SZ > HC at trust: left anterior insula (-38, 10, -2), group difference driven by early trials
- HC > SZ, expectation violation at reciprocity: right DLPFC (42, 18, 12), left precentral gyrus (-46, -16, 56)
- HC > SZ, payoff parametric modulation at feedback: right putamen (32, -8, 0), left putamen (-28, -18, 4)
- Whole-brain regression on tau (willingness to trust), group level: MCC at investment cue (2, 22, 26)
- left DLPFC at trust choice (-46, 32, 14)
- precuneus after trust choice (-14, -54, 30)
- ACC x model-based expectation rho_t at investment cue (14, 38, 2)
- VMPFC x trialwise investment at trust choice, negative (8, 38, -2)
- caudate (-6, 10, 6) and angular gyrus (40, -54, 30) x model-based action utilities at trust choice
- right anterior insula x average payoff at feedback (44, 16, -4)
- tau modulation, HC > SZ: right putamen at trust choice (26, 6, 4)
- action-utility-related precuneus (18, -54, 34), right putamen (26, 6, 2) and left putamen (-24, 10, -4)
- PPI, right putamen seed, HC > SZ at feedback: precuneus (4, -58, 26)
- this connectivity correlated with individual payoff (r = -0.23)
- All results whole-brain corrected, voxel-defining threshold p < .005 with cluster-level FWE p < .05. No effect sizes are reported for any imaging contrast.

**Key regions:** Dorsal striatum (caudate/putamen) more engaged in controls than patients during trust choice and during payoff-modulated feedback, and more strongly coupled to willingness to trust and to model-based action utilities in controls; anterior insula hyperactive in patients early in the game; right DLPFC tracks expectation violation more in controls; precuneus tracks willingness to trust and action utilities, and its functional connectivity with right putamen at feedback is reduced (more negative) in patients and predicts lower payoffs.

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, insula, vmPFC, ACC, dlPFC, PCC/precuneus, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| right caudate/putamen (HC > SZ, trust choice) | 16 | 18 | 2 |
| left anterior insula (SZ > HC, trust) | -38 | 10 | -2 |
| right DLPFC (HC > SZ, expectation violation at reciprocity) | 42 | 18 | 12 |
| left precentral gyrus (HC > SZ, expectation violation at reciprocity) | -46 | -16 | 56 |
| right putamen (HC > SZ, payoff modulation at feedback) | 32 | -8 | 0 |
| left putamen (HC > SZ, payoff modulation at feedback) | -28 | -18 | 4 |
| middle cingulate cortex (tau modulation, investment cue) | 2 | 22 | 26 |
| left DLPFC (tau modulation, trust choice) | -46 | 32 | 14 |
| precuneus (tau modulation, after trust choice) | -14 | -54 | 30 |
| anterior cingulate cortex (tau x model-based expectation rho_t, investment cue) | 14 | 38 | 2 |
| VMPFC (tau x trialwise investment, trust choice; negative) | 8 | 38 | -2 |
| caudate (tau x model-based action utilities, trust choice) | -6 | 10 | 6 |
| angular gyrus (tau x model-based action utilities, trust choice) | 40 | -54 | 30 |
| right anterior insula (tau x average payoff, feedback) | 44 | 16 | -4 |
| right putamen (tau modulation, HC > SZ, trust choice) | 26 | 6 | 4 |
| precuneus (action-utility x tau, HC > SZ) | 18 | -54 | 34 |
| right putamen (action-utility x tau, HC > SZ) | 26 | 6 | 2 |
| left putamen (action-utility x tau, HC > SZ) | -24 | 10 | -4 |
| precuneus (PPI with right putamen seed, HC > SZ, feedback) | 4 | -58 | 26 |

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry, Neuroscience

**Method:** fMRI

**Population:** clinical and healthy comparison: adults with an ICD-10 schizophrenia diagnosis on antipsychotic medication (clozapine excluded) and healthy adult controls with no psychiatric history and no first-degree relative with psychotic illness (schizophrenia group 22-60 years (M = 42.92, SD = 10.0); healthy controls 23-55 years (M = 34.05, SD = 9.76))

**Sample size:** N=78: 39 individuals with an ICD-10 schizophrenia diagnosis (22-60 years; M = 42.92, SD = 10.0), all currently on antipsychotic medication with clozapine-treated patients excluded, and 39 healthy controls (23-55 years; M = 34.05, SD = 9.76), described by the authors as matched for age, sex and socioeconomic background. Sex breakdown is not given. Behavioral analyses use df = 76 (t(76)) implying all 78 contributed behavior; one analysis reports t(70) for the stochasticity parameter and t(38) for within-group policy-change tests, and the number of participants with usable fMRI is never stated.

**Publication type:** preprint

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The paper contains no dedicated limitations section or paragraph. The only self-critical or hedging statements in the discussion are: 'different behavioral strategies may underlie SZ patients' greater choice variability. One possibility is that patients adopted a simpler "all-or-nothing" heuristic than other more computationally-intensive inference processes, choosing to either manifest high levels of trust or radical distrust. Alternatively, their decisions may have been characterized by general inconsistency or noise'
- 'behavioral inconsistency may also contribute to this underweighting of priors in social contexts'
- 'This did not happen in our task, as we preprogrammed our trustees to be stubbornly benevolent. Future studies could test whether in social interactions, variable behavior in individuals with SZ might confuse their interacting partners, making them manifest contradicting responses'
- and, on the putamen-precuneus coupling, 'The interplay between these two brain regions might represent a compensatory dynamic'.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- all_models_tested (LOW): only three model classes are named in the main text; the identities, equations and parameter counts of M1-M7 live in Tab. S1, which is unavailable. winning_model (MEDIUM): the utility equation is reproduced as printed, but the symbols e_t, s_t and eta_t are never defined in the main text and my reading of them as endowment, amount shared and tripling multiplier is inferred from the Fig. 3A schematic, not stated. model_params (MEDIUM): only rho_0 has reported group means; tau_positive, tau_negative and chi group means appear only as bar plots. model_comparison_metric (MEDIUM): BIC is named but no numeric BIC values are given, only bars in Fig. 3B. sample_size (MEDIUM): the number of participants with usable fMRI data is never stated, and the varying degrees of freedom (76, 70, 38) are not explained. coordinates_peak (MEDIUM): taken from figure captions rather than a cluster table; the cited supplementary tables could not be consulted. wc_rule3 (MEDIUM): simulation is described as part of ABC fitting and of the recovery analyses and the posterior predictive checks, but no a priori simulation of model behavior before fitting is reported. wc_rule6 (MEDIUM): the claim of 'high model ... recoverability' is asserted in the Results but nothing corresponding appears in Methods, so scored Partial under the contract exception. effect_size (HIGH, but negative finding): I confirmed by reading the whole text that no standardized effect size is reported for any group comparison.

---

Study ID `f7fac0fdb6ccbb632_s1` · [Open this study on the review website](../index.html#paper/bellucci2025a)
