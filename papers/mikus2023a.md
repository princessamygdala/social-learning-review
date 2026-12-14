# Mikus et al. (2023)

**Blocking D2/D3 dopamine receptors increases volatility of beliefs when we learn to trust others**

Mikus, N., Eisenegger, C., Mathys, C., Clark, L., Müller, U., Robbins, T. W., Lamm, C., & Naef, M. (2023). Blocking D2/D3 dopamine receptors in male participants increases volatility of beliefs when learning to trust others. *Nature Communications, 14*, 4049. https://doi.org/10.1038/s41467-023-39823-5

2023 · preprint · [DOI: 10.1038/s41467-023-39823-5](https://doi.org/10.1038/s41467-023-39823-5)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, pharmacological, Healthy adults, Pharmacology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether blocking D2/D3 dopamine receptors with a high dose of sulpiride increases belief updates by reducing the precision (increasing the volatility) of beliefs about other people's trustworthiness in a repeated trust game, and whether this effect is more pronounced in Taq1a A1+ carriers with higher endogenous dopamine.

**Study focus (LLM generated):** Pharmacological (D2/D3 dopamine receptor antagonism with 800 mg sulpiride) and genetic (Taq1a polymorphism) modulation of trust learning: how participants update beliefs about two partners' trustworthiness (prosocial attitude) across repeated rounds of a trust game, and specifically how dopamine regulates the volatility, and hence the precision, of those beliefs and the resulting precision weights on prediction errors.

**Task description:** Participants played 25 rounds of a multi-round trust game as the investor against each of two pre-programmed trustees (a 'good' trustee who betrayed on 7 of 25 trials and a 'bad' trustee who betrayed on 18 of 25 trials), investing any integer from 0 to 10 points from a 10-point endowment, which was tripled before reaching the trustee. The trustee then either equalized the payoff or betrayed and kept everything; participants were told the trustees were real people who had given their responses weeks earlier, so that investments would reflect belief uncertainty rather than strategic influence. Participants received a single oral dose of 800 mg sulpiride or placebo in a randomized double-blind parallel-group design and were stratified by Taq1a genotype (A1+ vs. A2 homozygotes).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; the trustee's binary back-transfer (equalize vs. betray) on each round |
| Target (learns about) | other; the trustee's trustworthiness (probability of reciprocating), and the volatility/precision of that belief |
| f, model | hierarchical Gaussian filter |
| θ, parameters | ω (belief volatility), Delta-ω (good-vs-bad trustee difference in ω), γ (choice uncertainty / probability-weighting exponent), η (trustworthiness slope), mu_0 (initial belief); plus 10 ordinal-logit intercepts c_1..c_10 estimated at the group level only |
| Y, fit to | choice behavior (trial-by-trial investments on the 0-10 ordinal scale in the repeated trust game) |

## Computational level

**Players:** Single agent (participant, always the investor), dyadic and sequential against two separate partners (one 'good' and one 'bad' pre-programmed trustee); no real interaction, partner responses were fixed in advance.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Modulators and contexts of learning; Uncertainty and change; Trust and trustworthiness; Pharmacological intervention; Uncertainty and change

**Agent goal:**

- Prediction: Predicting whether each trustee will equalize or betray on the next round, formalized as the HGF belief mean mapped through a sigmoid to the probability of a positive back-transfer.
- Inference: Inferring each trustee's trustworthiness (prosocial attitude) and the uncertainty/precision of that belief from the sequence of binary back-transfers, with a participant-level belief volatility parameter omega.
- Action / policy: Selecting how much of the 10-point endowment to invest in each trustee on each round, modeled with an ordered-logistic response model with choice uncertainty (gamma) and trustworthiness slope (eta) parameters.

**Partner type:** artificial (Two pre-programmed trustees (good: betrayed on 7/25 trials; bad: betrayed on 18/25); participants were led to believe they were real people who had given their answers weeks earlier and that their decisions would affect those people's payoffs.)

**Setting:** lab

**Stimuli:** Monetary points (converted at 2 pence per point) presented in an on-screen trust-game interface; investment entered on an 11-point ordinal scale (0-10); binary partner feedback (equalize vs. betray). No faces or verbal descriptions of the partners are reported; the partners were described to participants as real people who had already responded.

### Main results and effect sizes

- Sulpiride increased the absolute trial-to-trial change in investment relative to placebo (b = 0.633, 95% CrI [0.117, 1.115], d = 0.239, 95% CrI [0.045, 0.42]), with the largest difference on the final trial (b = 0.863, 95% CrI [0.289, 1.411], d = 0.325, 95% CrI [0.109, 0.531]) and a small Trial x Treatment interaction (b = 0.457, 95% CrI [-0.069, 0.99], d = 0.172, 95% CrI [-0.026, 0.373]).
- In a model adding genotype and trustee, the main effect of treatment held (b = 0.595, 95% CrI [0.112, 1.098]) and there was a three-way Treatment x Genotype x Trial interaction (b = 0.053, 95% CrI [0.01, 0.098]), while the two-way Treatment x Genotype interaction was not credible (b = -0.284, 95% CrI [-1.266, 0.708]).
- Sulpiride increased the proportion of reciprocal trials (b_logodds = 0.339, 95% CrI [0.048, 0.661]); credible within the A1+ group (b_logodds = 0.469, 95% CrI [0.052, 0.914]) but not the A1- group (b_logodds = 0.209, 95% CrI [-0.212, 0.643]), with a non-credible drug x genotype interaction (b_logodds = -0.263, 95% CrI [-0.867, 0.329]).
- Sulpiride increased belief volatility omega (b = 0.831, 95% CrI [0.115, 1.533], d = 0.65, 95% CrI [0.088, 1.283]), with a drug x genotype interaction (b = -1.506, 95% CrI [-2.649, -0.411], d = -1.175, 95% CrI [-2.238, -0.306]); the effect was carried by A1+ carriers (b = 1.598, 95% CrI [0.727, 2.465], d = 1.25, 95% CrI [0.533, 2.119]) and absent in A1- (b = 0.076, 95% CrI [-0.874, 0.985], d = 0.06, 95% CrI [-0.683, 0.783]).
- Sulpiride increased average precision weights on prediction errors (d = 0.452, 95% CrI [0.081, 0.704]), driven by A1+ (d = 1.042, 95% CrI [0.225, 1.424]) and absent in A2 homozygotes (d = -0.202, 95% CrI [-0.482, 0.103]), interaction d = 1.244, 95% CrI [0.335, 1.714]; within the A1+ sulpiride group, precision weights scaled with log sulpiride serum level (b = 0.356, 95% CrI [0.045, 0.663]).
- No credible group difference in initial trustworthiness belief mu_0 (b = -0.143, 95% CrI [-0.68, 0.389]).
- Sulpiride decreased the choice-uncertainty parameter gamma, i.e. increased stochasticity of investment selection (b = -1.049, 95% CrI [-1.6, -0.502], d = -0.979, 95% CrI [-1.535, -0.455]); smaller in A1+ (b = -0.646, 95% CrI [-1.272, -0.033], d = -0.608) and larger in A1- (b = -1.44, 95% CrI [-2.261, -0.639], d = -1.351).
- Sulpiride increased the proportion of 'mistake' trials (b_logodds = 1.172, 95% CrI [0.443, 1.992]), driven by the A1- group (b_logodds = 1.876, 95% CrI [0.781, 3.032]) and absent in A1+ (b_logodds = 0.468, 95% CrI [-0.535, 1.537]).
- Sulpiride increased the trustworthiness slope eta (b = 1.459, 95% CrI [0.532, 2.42], d = 0.941, 95% CrI [0.331, 1.58]).
- Parameter-behavior validation: omega correlated with reciprocity (r = 0.277, df = 74) and log gamma correlated negatively with the proportion of mistake trials (r = -0.592, df = 74).
- No drug effect in the single-round control games: positive-reciprocity back-transfer (b = -0.023, 95% CrI [-6.605, 6.263], d = 0.000, 95% CrI [-0.032, 0.03]) and negative-reciprocity punishment (b = 1.552, 95% CrI [-0.903, 3.98], d = 0.2, 95% CrI [-0.114, 0.513]).
- Manipulation check: sulpiride raised plasma prolactin (delta = 33.1 mg/ml) versus placebo (delta = -0.91 mg/ml); no credible drug effects on mood, heart rate, blood pressure or self-reported side effects after correction for multiple testing.

**Effect sizes:**

- Investment update main effect d = 0.239 [0.045, 0.42]; last-trial d = 0.325 [0.109, 0.531]; Trial x Treatment d = 0.172 [-0.026, 0.373]. Belief volatility omega: drug d = 0.65 [0.088, 1.283]; drug x genotype d = -1.175 [-2.238, -0.306]; A1+ d = 1.25 [0.533, 2.119]; A1- d = 0.06 [-0.683, 0.783]. Precision weights: drug d = 0.452 [0.081, 0.704]; A1+ d = 1.042 [0.225, 1.424]; A1- d = -0.202 [-0.482, 0.103]; interaction d = 1.244 [0.335, 1.714]. Choice uncertainty gamma: d = -0.979 [-1.535, -0.455]; A1+ d = -0.608 [-1.206, -0.031]; A1- d = -1.351 [-2.133, -0.601]. Trustworthiness slope eta: d = 0.941 [0.331, 1.58]. Correlations: omega with reciprocity r = 0.277; log gamma with mistake trials r = -0.592. Single-round games: positive reciprocity d = 0.000 [-0.032, 0.03]; negative reciprocity d = 0.2 [-0.114, 0.513]. Reciprocal- and mistake-trial effects are reported in log-odds regression coefficients rather than standardized effect sizes.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (one of two pre-programmed trustees, believed to be real people who had responded weeks earlier) [social] |
| Source content | action/policy and outcome - the trustee's binary back-transfer decision (equalize vs. betray), which simultaneously determines both players' monetary payoffs (joint outcome), so the observed feedback is the partner's action expressed as an outcome [social] |
| Target type | other (the specific trustee; beliefs are tracked separately for the 'good' and 'bad' trustee) [social] |
| Target content | state (mental state; the trustee's trustworthiness / prosocial attitude, represented as the latent probability that the trustee will equalize) [social] |

## Algorithmic level

**Winning model:** HGF (Gaussian random walk over trustworthiness, inverted by Hierarchical Gaussian Filter) + ordinal-logistic response model with probability weighting; 4 subject-level parameters (omega, mu_0, eta, gamma) plus Delta-omega for the good-vs-bad trustee difference and 10 group-level ordinal intercepts

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** Hierarchical Gaussian Filter (Bayesian belief updating over a Gaussian random walk) combined with an ordered-logit observation model incorporating a probability-weighting function

**Class:** precision-weighted prediction error learning about a latent social trait; volatility estimation with a probabilistic action-selection (choice stochasticity) mapping

**MB / MF / Bayesian:** Bayesian (hierarchical Bayesian belief updating / HGF; not an MB-MF reinforcement learning dissociation)

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- omega [S] - belief volatility, the log step size of the Gaussian random walk on the partner's trustworthiness, governing how quickly beliefs about that partner can change; Delta-omega [S] - modeled difference in omega between the good and the bad trustee; mu_0 [S] - initial belief about the trustee's trustworthiness; eta [S] - trustworthiness slope, the degree to which inferred trustworthiness maps onto investment; gamma - choice uncertainty (probability-weighting exponent, estimated in log space), analogous to an inverse-temperature parameter, with higher values producing more extreme (0 or 10) investments; c_k (k = 1..10) - ordinal-logit intercepts, estimated at the group level only. Derived trial-wise quantities: mu(t), sigma(t)/pi(t), prediction error delta(t) and precision weight psi(t). Group-level means of the fitted parameters are NOT reported numerically anywhere in the main text or supplement; only priors (mu_omega ~ N(-2,1), mu_Delta-omega ~ N(0,1), mu_eta ~ N(10,1), mu_gamma ~ N(0,0.5), mu_mu0 ~ N(0,1), c_k ~ N(0,5), sigma ~ HalfNormal(0,0.2), R ~ LKJcorr(2)) and boxplots of participant-level posterior means are given.

**Update rule (LLM generated):**

```text
Generative model: x^{(t)} ~ Normal(x^{(t−1)}, e^ω); BT^{(t)} = Bernoulli(s(x^{(t)})), s(x) = 1/(1 + e^x) (as printed). Update equations: p(BT^{(t)} = equalize) = s(μ^{(t)}); δ^{(t)} = BT^{(t)} − s(μ^{(t)}); μ^{(t+1)} = μ^{(t)} + ψ_t PE; ψ_t = 1/π^{(t+1)}; π^{(t+1)} = 1/(1/π^{(t)} + exp(ω)) + (s(μ^{(t)}) ∗ (1 − s(μ^{(t)})) (Methods, 'Computational modelling: Generative Model' and 'Model inversion and update equations', bioRxiv version p. 19-20)
```

**Social term (LLM generated):**

```text
The whole hidden state is social: x(t) is the belief about the other player's trustworthiness and BT(t) is the trustee's back transfer, so PE = δ(t) = BT(t) − s(μ(t)) is a social prediction error weighted by ψ_t = 1/π(t+1). Response model: P(I(t) = k) ~ Ordered-Logit(β ∗ pw(s(μ(t))), C), pw(x, γ) = x^γ / (x^γ + (1−x)^γ) (Methods, 'Model inversion and update equations'); the participant-level parameters (ω, Δω, γ, η, μ_0) ~ MVNormal(μ, S) (Parameter Estimation)
```

**Social parameter(s):** omega (belief volatility) [S]: the trial-to-trial volatility the participant ascribes to a specific partner's trustworthiness, which sets the precision of prior beliefs about that person and hence the precision weight psi on social prediction errors; Delta-omega [S]: how much that volatility differs between the good and the bad trustee; mu_0 [S]: prior belief about a stranger's trustworthiness before any interaction; eta [S]: how strongly inferred trustworthiness translates into invested money.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| HGF with probability weighting (winning model) | Hierarchical Gaussian Filter + ordered-logit response model with probability-weighting function | 4 | LOOIC (trial-based leave-one-out information criterion, loo package); best predictive density; also highest correlation between actual and model-predicted investments |
| HGF with coupling parameter kappa and no gamma | Hierarchical Gaussian Filter + ordered-logit response model without probability weighting |   | LOOIC; worse predictive density than the winning model |
| Rescorla-Wagner with separate learning rates for positive and negative feedback | Rescorla-Wagner |   | LOOIC; worse predictive density and lower actual-vs-predicted investment correlation than the winning model |

**Comparison metric:** LOOIC (trial-based leave-one-out information criterion, loo package in R; loo_compare relative predictive density with standard errors), supplemented by correlations between actual and model-predicted investments

**Fitting method:** Hierarchical Bayesian fit: participant-level and group-level parameters, and the drug/genotype/interaction regression coefficients on every computational parameter, estimated in a single inferential step in Stan (4 chains, 3200 iterations, 800 warm-up, Gelman-Rubin R-hat <= 1.01). Participant-level parameters drawn from a multivariate Gaussian with an LKJ prior on the correlation matrix. Combines individual-level and group-level fitting.

**Fitted data:** choice behavior (trial-by-trial investments on the 0-10 ordinal scale in the repeated trust game)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging). The behavioral/pharmacological contrasts were sulpiride vs. placebo, A1+ vs. A1- (Taq1a) genotype, their interaction, and good vs. bad trustee, applied to investment updates, reciprocal and mistake trials, and to every computational parameter.

**Key regions:** N/A (no neuroimaging). The authors interpret their findings in terms of striatal D1/D2 direct- and indirect-pathway signaling and corticostriatal gain control, but no brain data were collected in this study.

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Pharmacology

**Method:** behavioural (pharmacological, randomized double-blind placebo-controlled parallel-group design; sulpiride serum levels and prolactin assays; Taq1a genotyping). No neuroimaging.

**Population:** Healthy adult male volunteers (no history of neurological or psychiatric disorder), genotype-stratified on the Taq1a polymorphism (A1 carriers vs. A2 homozygotes), tested under acute pharmacological challenge (800 mg sulpiride vs. placebo, randomized double-blind parallel groups). (19-44 years (mean 32.1))

**Sample size:** N=78 male participants recruited from the Cambridge BioResource, aged 19-44 (mean 32.1); 2 excluded (one uncomfortable in the testing room, one did not understand the task instructions), leaving N=76 analyzed. Group breakdown: A1+ placebo n=17, A1+ sulpiride n=21, A1- (A2 homozygote) placebo n=21, A1- sulpiride n=17. Prolactin data excluded for 3 volunteers (blood contamination) and mood data for 1 (technical issue). Groups matched on age, BMI, general and verbal IQ (all p > 0.30).

**Publication type:** preprint

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The paper has no dedicated limitations section
- the following are the authors' own qualifications, quoted or closely paraphrased from the discussion and methods. "Alternatively, it is possible that the increased action variability resulted from noise in belief updating and not in choice selection per se"
- "It is however up to future studies to directly test this proposal in patients" (regarding the claim that antipsychotics open a therapeutic window)
- "In an ideal case, we would estimate all 10 intercepts for each subject, which was not feasible with our data"
- the authors also note that their finding that D2/D3 blockade increases learning rates "may seem to be at odds with previous work" and attribute the discrepancy partly to genotype composition of earlier samples and partly to their use of an 11-point ordinal investment scale.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params - MEDIUM: parameter list and roles are stated explicitly, but no fitted group means or participant-level summary values are reported anywhere, so mean fitted values could not be extracted (priors only). all_models_tested - MEDIUM: the identity of the three compared models is explicit, but n_params for the alternative HGF (with kappa, without gamma) and for the Rescorla-Wagner model is never stated, and numeric LOOIC values are not reported. wc_rule3 - MEDIUM: simulations are clearly reported for parameter recovery and posterior predictive checking, but the paper does not describe simulating the model before fitting real data in the Wilson & Collins sense, so scored Partial rather than Yes. effect_size for reciprocal- and mistake-trial analyses - MEDIUM: reported only as log-odds regression coefficients, not as standardized effect sizes. eligibility_flag - MEDIUM: judgment call on the automated-partner criterion; the trustees were pre-programmed but were presented as, and believed to be, real people. publication_type / citation - HIGH for the preprint as read, but see other_notes: a peer-reviewed version exists.

---

Study ID `70fb01c0c1e0b34f0_s1` · [Open this study on the review website](../index.html#paper/mikus2023a)
