# Hula et al. (2018)

**A model of risk and mental state shifts during social interaction**

Hula, A., Vilares, I., Lohrenz, T., Dayan, P., & Montague, P. R. (2018). A model of risk and mental state shifts during social interaction. *PLoS Computational Biology*, *14*(2), e1005935. https://doi.org/10.1371/journal.pcbi.1005935

2018 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1005935](https://doi.org/10.1371/journal.pcbi.1005935)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Clinical or lesion, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Treating partners as risk-averse and as liable to become irritated, and as able to represent the other's irritation, improved the account of repeated trust exchange substantially. Breakdown was concentrated in a subtype of trustee who either lacked guilt over inequity or failed to anticipate the partner's irritation, and this subtype was over-represented among people with borderline personality disorder, so the contribution is a decomposition of who drives the failure rather than a general group deficit.

**Research question (LLM generated):** Whether adding risk aversion and irritability to a recursive mentalizing model of repeated exchange explains why cooperation breaks down, and which player types drive it.

**Study focus (LLM generated):** Social risk aversion and irritation-driven mental-state shifts in a multi-round trust game, modeled with an I-POMDP; a specific player subtype drives trust breakdown, with implications for borderline personality disorder

**Task description:** In a 10-round multi-round trust game, an investor receives 20 monetary units each round, chooses how much to invest with a trustee (amount tripled by experimenter), and the trustee decides how much to return; 93 healthy investors were paired with either 55 BPD-diagnosed trustees or 38 matched healthy control trustees.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (dyadic partner); partner's investment/return actions in repeated trust game |
| Target (learns about) | Other (dyadic partner); partner's cooperativeness (guilt/inequality aversion) and irritability/emotional state |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | α (guilt/inequality aversion), P (planning horizon), k (ToM level), β (inverse temperature), ω (risk aversion) / b(ω) (belief about investor risk aversion, trustee side), ζ (irritability), q(ζ) (irritation belief) |
| θ, social parameter | α |
| Y, fit to | choice behavior (investment and return decisions across 10 rounds) |

## Computational level

**Players:** Multi-agent (dyad), asymmetric (investor dominant; trustee subordinate)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trust and trustworthiness; Strategic and recursive reasoning; Emotion inference; Reciprocity; Fairness and inequity

**Agent goal:**

- Inference: Inferring the partner's hidden type under partial observability: their guilt/inequality-aversion preference, their degree of social risk aversion, and their current irritation state and propensity to become irritated.
- Action / policy: Choosing how much to invest (investor) or repay (trustee) on each of the ten rounds given beliefs about the partner's type and irritation.
- Simulation / planning: Planning over the remaining rounds within the I-POMDP cognitive hierarchy, including simulating how one's own choice may shift the partner's internal state and forestall a breakdown in cooperation.

**Partner type:** human (Real human dyads: 93 healthy investors paired with 55 trustees diagnosed with borderline personality disorder or 38 matched healthy control trustees.)

**Setting:** lab

**Stimuli:** Monetary endowments, investment/return amounts (numerical), no visual stimuli beyond game interface

### Main results and effect sizes

- Main Results:
- Full model (with risk aversion + irritation) predicts 43% of investor choices (chance = 20%) and 47% of trustee choices
- Investor average NLL improved from 12.96 (original model) to 9.68 (with risk aversion) to 8.4 (full model)
- Trustee average NLL improved from 11.37 to 9.5 (with risk aversion) to 7.6 (full model)
- Investor BIC improved from 27.3 to 21.68 (risk aversion) to 20.05 (full model)
- Trustee BIC improved from 24.1 to 21.4 (risk aversion) to 18.5 (full model)
- Risk aversion model vs. original: LRT p < 10^-46 (investor), p < 10^-11 (trustee)
- Full model vs. risk aversion model: LRT p = 0.006 (investor), p < 10^-12 (trustee)
- BPD trustees had significantly lower guilt than HC trustees (α^T: 0.32 vs. 0.49, p = 0.04 uncorrected)
- Higher proportion of guilt α^T = 0 in BPD (p = 0.02, χ² test, uncorrected)
- Irritation-ignorant setting (q^T(z) = 0) more common in BPD trustees (p = 0.03, χ² test, uncorrected)
- "Perilous" trustees (guilt-less or irritation-unaware): 60% in BPD vs. 29% in HC (p = 0.003, χ² test; survives Bonferroni correction for 7 comparisons, p < 0.05)
- Cross-game validation: risk aversion ω correlated with ultimatum game envy ρ (r = 0.16, p = 0.028 uncorrected) and inverse temperature β_u (r = -0.158, p = 0.036 uncorrected) in n = 178 sample

**Effect sizes:**

- Main Results:
- Full model (with risk aversion + irritation) predicts 43% of investor choices (chance = 20%) and 47% of trustee choices
- Investor average NLL improved from 12.96 (original model) to 9.68 (with risk aversion) to 8.4 (full model)
- Trustee average NLL improved from 11.37 to 9.5 (with risk aversion) to 7.6 (full model)
- Investor BIC improved from 27.3 to 21.68 (risk aversion) to 20.05 (full model)
- Trustee BIC improved from 24.1 to 21.4 (risk aversion) to 18.5 (full model)
- Risk aversion model vs. original: LRT p < 10^-46 (investor), p < 10^-11 (trustee)
- Full model vs. risk aversion model: LRT p = 0.006 (investor), p < 10^-12 (trustee)
- BPD trustees had significantly lower guilt than HC trustees (α^T: 0.32 vs. 0.49, p = 0.04 uncorrected)
- Higher proportion of guilt α^T = 0 in BPD (p = 0.02, χ² test, uncorrected)
- Irritation-ignorant setting (q^T(z) = 0) more common in BPD trustees (p = 0.03, χ² test, uncorrected)
- "Perilous" trustees (guilt-less or irritation-unaware): 60% in BPD vs. 29% in HC (p = 0.003, χ² test; survives Bonferroni correction for 7 comparisons, p < 0.05)
- Cross-game validation: risk aversion ω correlated with ultimatum game envy ρ (r = 0.16, p = 0.028 uncorrected) and inverse temperature β_u (r = -0.158, p = 0.036 uncorrected) in n = 178 sample

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (dyadic partner — investor or trustee) [social] |
| Source content | action/policy (investment or return choices) [social] |
| Target type | other (dyadic partner) [social] |
| Target content | state (mental state; guilt/inequality aversion and irritability) [social] |

## Algorithmic level

**Winning model:** I-POMDP with Fehr-Schmidt utility, risk aversion, irritation, and irritation belief (7 params per subject: α, P, k, β, ω/b(ω), ζ, q(ζ))

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** POMDP

**Class:** Belief updating; multi-agent planning under partial observability; theory of mind inference

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- α (guilt/inequality aversion) [S]: {0, 0.4, 1} — measure of tendency to reach fair outcome; intentional parameter inferred about partner via Bayesian updating
- P (planning horizon): {1, 2, 3, 4} — number of steps planned ahead
- k (Theory of Mind level) [S]: investors {0, 2, 4}, trustees {0, 1, 3} — depth of recursive mentalizing
- β (inverse temperature): {1/4, 1/3, 1/2, 1} — certainty of choice preference
- ω (risk aversion, investor) [S]: {0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8} — value of money kept vs. potential money gained
- b(ω) (risk aversion belief, trustee) [S]: {0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8} — trustee's belief about investor's risk aversion
- ζ (irritability) [S]: {0, 0.25, 0.5, 0.75, 1.0} — tendency to retaliate on worse-than-expected partner actions
- q(ζ) (irritation belief/awareness) [S]: {0, 1, 2, 3, 4} — initial belief about partner's irritability

**Update rule (LLM generated):**

```text
Methods (p. 5-6): initial belief B_0 ~ DirMult(d_0), d_0 = (1,1,1); 'the posterior distribution is approximated as a Dirichlet-Multinomial distribution with the parameters of the Dirichlet prior being updated to' d^i_{t+1} = d^i_t + P[o_{t+1} = observed action | α_partner = α_i]; choice Eq. 3: π(a, h) = P[a|h] = e^{βQ(a, h)} / Σ_{b∈A} e^{βQ(b, h)}; irritation weight Eq. 8: ν_i = min{ν_i + ζ, 1.0} given unfavorable investment or return, Eq. 9: ν_i = max{ν_i − ζ, 0.0} given favorable investment or return; policy mixture π_i(a, h) = (1 − ν_i) π̃_i(a, h) + ν_i π_ι(a, h)
```

**Social term (LLM generated):**

```text
Fehr-Schmidt utility (Methods, p. 3, 5): r_I(a_I, a_T; α_I) = w_I(a_I, a_T) − α_I max{w_I(a_I, a_T) − w_T(a_I, a_T), 0}; r_T(a_I, a_T; α_T) = w_T(a_I, a_T) − α_T max{w_T(a_I, a_T) − w_I(a_I, a_T), 0}; risk aversion Eq. 7: w_I(a_I, a_T) = ω_I(20 − a_I) + a_T; belief over partner's guilt α (and irritability ζ, 'in exactly the same way as about the partner's guilt') updated by d^i_{t+1} = d^i_t + P[o_{t+1} = observed action | α_partner = α_i]
```

**Social parameter(s):** α (guilt) — captures other-regarding preference/inequality aversion; k (Theory of Mind) — depth of recursive social reasoning; ζ (irritability) — propensity for anger/retaliation in response to partner defection; q(ζ) (irritation awareness) — belief about partner's irritability; ω/b(ω) (social risk aversion / belief about it) — valuation of kept vs. socially exchanged money

**Social parameter, fitted value:** α

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Original I-POMDP (α, P, k) | I-POMDP | 3 | BIC, LRT |
| I-POMDP + variable temperature (α, P, k, β) | I-POMDP | 4 | BIC, LRT |
| I-POMDP + risk aversion investor side (α, P, k, β, ω) | I-POMDP | 5 | BIC, LRT |
| I-POMDP + risk aversion belief trustee side (α, P, k, β, b(ω)) | I-POMDP | 5 | BIC, LRT |
| I-POMDP + risk aversion + irritability only (α, P, k, β, ω, b(ω), ζ) | I-POMDP | 6 | BIC, LRT |
| Full I-POMDP (α, P, k, β, ω, b(ω), ζ, q(ζ)) | I-POMDP | 7 | BIC, LRT |

**Comparison metric:** Likelihood Ratio Test (LRT; nested models compared via χ² statistic on summed NLL across subjects) and Bayesian Information Criterion (BIC) with small-sample correction

**Fitting method:** individual-level-fit (maximum likelihood estimation per subject, grid search over discrete parameter values)

**Fitted data:** choice behavior (investment and return decisions across 10 rounds)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A — no neuroimaging in this study

**Key regions:** N/A — no neuroimaging in this study

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychology

**Method:** behavioral

**Population:** mixed

**Sample size:** N = 186 (93 dyads: 93 healthy investors paired with 55 BPD trustees + 38 matched healthy control trustees). Data from King-Casas et al. (2008). Additional cross-validation sample: N = 178 healthy subjects (MRT + ultimatum game, supplement).

**Publication type:** peer-reviewed journal

**Preregistered:** No (post hoc reanalysis of existing dataset; "perilous" group hypothesis derived post hoc)

**Role of modeling:** outcome / biomarker (Fitting an extended I-POMDP model to an existing trust-game dataset, parameters were compared between diagnostic groups: BPD trustees showed lower guilt and more irritation-unaware settings ('perilous' subtype) than matched healthy controls.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Psychiatric validity of model parameters has yet to be established
- lack of additional clinical scales and personality measures for the populations
- notion of perilousness derived post hoc on previously studied data
- computational costs of planning limit exact calculation to planning horizon of 4
- computational limitations force coarser representation of MRT than might be optimal in terms of possible subject actions and number of discrete parameter settings
- investor awareness parameter not very reliably recovered
- irritable subjects can be inferred as non-irritable if irritation is not excited during interaction.

**Future directions (from the paper):**

- Further work on a more substantial body of human data will be necessary to fine-tune the dynamics of irritation in social exchange.
- One first step might be to use the model as part of an optimal experimental design framework to realize a computer-based opponent that could extract the most out of each available choice.
- The psychiatric validity of our model parameters has yet to be established
- we are presently collecting new data that will allow a more comprehensive assessment.
- The notion of perilousness and its effects have been derived post hoc on the well studied data of earlier works
- we are working to test on newly collected data whether this notion and its effects can be reproduced.
- It would be most interesting to look for, and analyze the clinical correlates of, types analogous to perilousness for players who are in control of interactions, like the investors here.
- We hope that similar mechanisms [internal state-shifting] will also be useful to describe strategic interactions in other tasks, and we will also use it to guide the analysis of functional brain imaging data.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- effect_size: MEDIUM — effect sizes reported as NLL differences, BIC values, LRT p-values, proportions, and weak correlations; no standard Cohen's d or η² reported
- ecological_validity: MEDIUM — inferred from task description
- wc_guidelines rule 8: MEDIUM — validation is through simulate-and-compare rather than formal posterior predictive check

---

Study ID `a8ee4d53d01f352c4_s1` · [Open this study on the review website](../index.html#paper/hula2018a)
