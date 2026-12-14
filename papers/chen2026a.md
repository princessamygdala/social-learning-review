# Chen et al. (2026)

**Compensatory and impaired trust updating in mild cognitive impairment: Evidence from computational modeling and fMRI**

Chen, Y., He, H., Ding, Y., Tao, W., Guan, Q., & Krueger, F. (2026). Compensatory and impaired trust updating in mild cognitive impairment: Evidence from computational modeling and fMRI. NeuroImage, 334, 121956. https://doi.org/10.1016/j.neuroimage.2026.121956

2026 · peer-reviewed journal · [DOI: 10.1016/j.neuroimage.2026.121956](https://doi.org/10.1016/j.neuroimage.2026.121956)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 8

Tags: fMRI · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** Trust learning and trust dynamics (formation, maintenance and downward revision of trust) across repeated economic exchanges, compared between older adults with mild cognitive impairment (MCI) and cognitively normal older controls. The paper asks how belief-based reinforcement learning about two partners of opposite trustworthiness breaks down in MCI, and which neural systems (central executive network, default mode network, prediction-error-modulated connectivity) support or fail to support that updating.

**Task description:** Older adults played 60 rounds of a modified multi-round trust game in the scanner as the trustor, interleaved pseudo-randomly across two named trustees (30 trials each), choosing on each trial one of five investment levels (0, low, medium, high, full out of 10 points) which was tripled and sent to the trustee. One trustee was programmed to be cooperative (returning 100%, 150% or 200%) and the other non-cooperative (returning 100%, 75% or 50%), with the probability of the most extreme return rising by 10% per increase in the participant's investment up to 93%, and participants were paid according to their earnings.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; trial-by-trial repayment (return ratio) from a cooperative and a non-cooperative trustee |
| Target (learns about) | other; each trustee's trustworthiness (expected return), plus cross-partner spillover |
| f, model | Rescorla-Wagner or delta rule |
| θ, social parameter | alpha_good, alpha_bad, eta |
| Y, fit to | choice behavior (trial-by-trial investment level); model-derived prediction errors and parameters were subsequently used as fMRI regressors and second-level covariates |

## Computational level

**Players:** Single agent (participant as trustor), dyadic but repeated with two distinct partners (one cooperative, one non-cooperative trustee); partners were described as real older adults from the community but were computer-controlled.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trust and trustworthiness; Trait and impression learning; Reciprocity

**Agent goal:**

- Prediction: Predicting how much of the tripled investment each named trustee will return on the coming round, with the discrepancy from the actual return entering the model as the prediction error.
- Inference: Inferring each trustee's trustworthiness across repeated exchanges, and keeping the cooperative and the non-cooperative trustee apart when their trials are interleaved, which the interference factor (eta) quantifies.
- Evaluation: Evaluating the expected value of each of the five investment levels against the variance of returns, captured by the learning rates for cooperative and non-cooperative partners (alpha_good, alpha_bad), the inverse temperature (beta) and the risk sensitivity parameter (lambda).
- Action / policy: Choosing on each round one of five investment levels (0, low, medium, high, full out of 10 points) to send to the trustee currently facing the participant.

**Partner type:** artificial (The two named trustees were described as real older adults from the community but their return behavior was programmed (one returning 100-200 percent, the other 100-50 percent, with the extreme return becoming more likely as investment rose); two participants were excluded for not endorsing the partner manipulation.)

**Setting:** lab

**Stimuli:** Partner surnames as text labels ('Wang', 'Li'), five ordered investment options, and feedback as two colored bars (red = amount returned, blue = amount kept by the partner); monetary points convertible to Chinese Yuan.

### Main results and effect sizes

- Investment did not differ overall between groups, but partner condition mattered (cooperative M = 6.99 vs non-cooperative M = 5.05; partial eta-squared = 0.17) and there was a group x condition interaction (partial eta-squared = 0.06).
- Under the non-cooperative partner, MCI participants invested more than controls (MCI M = 5.67, SD = 1.66; NHC M = 4.52, SD = 2.17; r = 0.29), with no group difference in the cooperative condition (r = 0.11).
- Trial-wise analysis: MCI invested more than controls on trials 20-25 and 27-30 with the non-cooperative partner (cluster-corrected), indicating slower withdrawal of trust.
- Reaction times were longer for non-cooperative than cooperative partners (partial eta-squared = 0.42), with a group x condition interaction (partial eta-squared = 0.11); MCI were slower than controls only in the non-cooperative condition (Cohen's d = 0.65; cooperative d = 0.08).
- Model parameters: learning rate for the non-cooperative partner was lower in MCI (M = 0.20, SD = 0.23) than controls (M = 0.34, SD = 0.32), and the interference factor eta was higher in MCI (M = 0.22, SD = 0.35) than controls (M = 0.08, SD = 0.23). No group differences in alpha_good, beta, gamma or lambda.
- Absolute trial-by-trial prediction errors were larger in MCI than controls across trials 1-30 in the non-cooperative condition only (cluster-corrected).
- Parameter validity: interference factor correlated with TMT-B (r = 0.33); risk sensitivity lambda correlated negatively with lottery-game risk taking (r = -0.21).
- fMRI: during cooperative feedback MCI > NHC in right MFG, precuneus, right angular gyrus and left cerebellum; during non-cooperative feedback MCI < NHC in left middle temporal gyrus and right SFG; during decision phase MCI < NHC in right SFG and left IFG (opercular) for cooperative, and left IFG (triangular) and right MFG for non-cooperative.
- PE-modulated activation: MCI > NHC in right fusiform (cooperative) and MCI < NHC in right SFG (non-cooperative).
- PPI seeded in right SFG: reduced PE-modulated connectivity with right superior temporal gyrus/TPJ and right cerebellum in MCI under the non-cooperative partner.
- Covariate analysis: coupling between the non-cooperative learning rate and activity in left calcarine and left MFG was weaker in MCI; no significant effect for the interference factor.

**Effect sizes:**

- Partial eta-squared: partner condition on investment = 0.17; group x condition on investment = 0.06; group on investment < 0.001; partner condition on RT = 0.42; group x condition on RT = 0.11; group on RT = 0.04. Rank-sum effect sizes r: non-cooperative investment group difference r = 0.29, cooperative r = 0.11, initial-trust r = 0.18. Cohen's d: non-cooperative RT group difference d = 0.65, cooperative d = 0.08. Spearman correlations: interference factor with TMT-B r = 0.33; risk sensitivity with lottery-game investment r = -0.21. Model comparison reported as AIC/BIC values (full model AIC 175.85, BIC 171.18; null model AIC 209.62, BIC 213.77). Neuroimaging effects reported as peak T values and cluster sizes only, with no standardized effect size.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (one of two named trustees, 'Wang' and 'Li', presented as real older adults from the local community but in fact computer-controlled). [social] |
| Source content | outcome (the proportion of the tripled investment the trustee returned on that trial, shown as red/blue bars). The return is jointly determined by the participant's own investment and the partner's programmed repayment rule, so the observed outcome is partly **joint**. [social] |
| Target type | other (the same trustee; and, via the interference parameter eta, the other trustee as well). [social] |
| Target content | state (mental state; the partner's trustworthiness / expected return, held as a partner-specific expected value Q). [social] |

## Algorithmic level

**Winning model:** Belief-based RL with partner-specific expected values and cross-partner interference: Q_good_{t+1} = Q_good_t + alpha_good * delta_good_t + eta * (Q_good_{t+1} - Q_bad_{t+1}); Q_bad_{t+1} = Q_bad_t + alpha_bad * delta_bad_t + eta * (Q_bad_{t+1} - Q_good_{t+1}); EU(x) = (10 - x) + 3x * Q_t; U(x) = EU(x)^gamma - lambda * sigma^2 * (x/10)^2; P(x) = exp(beta * U(x)) / sum_x' exp(beta * U(x')). Six free parameters: alpha_good, alpha_bad, beta, gamma, lambda, eta.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / delta-rule reinforcement learning on partner-specific expected values, with a mean-variance utility transformation and softmax choice

**Class:** prediction error learning about partner trustworthiness, combined with risk-sensitive utility maximization over investment options

**MB / MF / Bayesian:** MF (model-free delta-rule value updating), with a descriptive risk-sensitive utility layer on top; no explicit model of the partner's decision process

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_good [S] (learning rate for the cooperative partner, range 0-1, init 0.5; MCI M = 0.34, SD = 0.34; NHC M = 0.41, SD = 0.31); alpha_bad [S] (learning rate for the non-cooperative partner, range 0-1, init 0.5; MCI M = 0.20, SD = 0.23; NHC M = 0.34, SD = 0.32); beta (inverse temperature, range 0-10, init 5; MCI M = 7.68, SD = 3.79; NHC M = 8.87, SD = 2.73); gamma (reward sensitivity exponent on expected utility, range 0-1, init 0.5; MCI M = 0.41, SD = 0.29; NHC M = 0.35, SD = 0.23); lambda (risk sensitivity, penalizing return variance, range 0-3, init 1.5; MCI M = 1.85, SD = 1.19; NHC M = 2.22, SD = 1.08); eta [S] (interference factor, cross-partner belief spillover, range 0-1, init 0.5; MCI M = 0.22, SD = 0.35; NHC M = 0.08, SD = 0.23).

**Social parameter(s):** alpha_good and alpha_bad: valence- and partner-specific learning rates governing how fast beliefs about a cooperative versus a non-cooperative trustee are updated from repayment feedback. eta: the interference factor, quantifying how much a belief update about one partner carries over onto the other partner, interpreted by the authors as an index of executive control over partner-specific representations. The authors additionally interpret beta as an index of social cognition (ability to build mental models of partners), which is a strong interpretive claim about a standard inverse-temperature parameter.

**Social parameter, fitted value:** alpha_good, alpha_bad, eta

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full belief-based RL model | delta-rule RL with mean-variance utility and softmax | 6 | AIC = 175.85; BIC = 171.18 |
| Reduced model: alpha_good fixed at 0.5 | same, one parameter fixed | 5 | AIC = 178.53; BIC = 186.17 |
| Reduced model: alpha_bad fixed at 0.5 | same, one parameter fixed | 5 | AIC = 184.70; BIC = 192.22 |
| Reduced model: beta fixed at 5 | same, one parameter fixed | 5 | AIC = 207.13; BIC = 209.51 |
| Reduced model: gamma fixed at 0.5 | same, one parameter fixed | 5 | AIC = 205.46; BIC = 207.78 |
| Reduced model: lambda fixed at 1.5 | same, one parameter fixed | 5 | AIC = 181.50; BIC = 183.34 |
| Reduced model: eta fixed at 0.5 | same, one parameter fixed | 5 | AIC = 174.75; BIC = 176.56 |
| Null model (no learning or social-cognitive structure) | null | not stated in main text or supplement | AIC = 209.62; BIC = 213.77 |

**Comparison metric:** AIC and BIC, compared between the full model, six reduced models (one parameter fixed at its initial value at a time) and a null model, with paired-sample t-tests on the AIC/BIC values

**Fitting method:** individual-level-fit (maximum likelihood estimation per participant)

**Fitted data:** choice behavior (trial-by-trial investment level); model-derived prediction errors and parameters were subsequently used as fMRI regressors and second-level covariates

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors: trial-by-trial prediction error as a parametric modulator of feedback-phase activity) plus univariate GLM contrasts and generalized PPI

**Analysis type:** whole-brain (voxel-wise p < 0.001 uncorrected, cluster-level FWE p < 0.05); the PPI seed was a 6 mm sphere defined functionally from the whole-brain PE-modulated group difference, so the connectivity analysis is seed-to-whole-brain

**Contrasts:**

- Feedback phase, cooperative partner: MCI > NHC (right MFG, precuneus, right angular gyrus/TPJ, left cerebellum)
- Feedback phase, non-cooperative partner: MCI < NHC (left middle temporal gyrus, right SFG)
- Decision phase, cooperative partner: MCI < NHC (right SFG, left IFG opercular)
- Decision phase, non-cooperative partner: MCI < NHC (left IFG triangular, right MFG)
- PE-modulated activation, cooperative: MCI > NHC (right fusiform)
- PE-modulated activation, non-cooperative: MCI < NHC (right SFG)
- PE-modulated gPPI with right SFG seed, non-cooperative: MCI < NHC (right STG/TPJ, right cerebellum)
- Second-level covariate (learning rate for non-cooperative partner x group), non-cooperative: MCI < NHC (left calcarine, left MFG)
- No standardized effect sizes are reported for any contrast
- only peak T values and cluster extents.

**Key regions:** Compensatory recruitment in MCI during cooperative feedback in right middle frontal gyrus (dlPFC), precuneus and angular gyrus/TPJ; reduced engagement of right superior frontal gyrus, middle temporal gyrus and inferior frontal gyrus during non-cooperative interaction; prediction-error signaling in right fusiform (cooperative) and right SFG (non-cooperative); weakened PE-modulated SFG-TPJ connectivity in MCI.

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Feedback phase, cooperative, MCI > NHC — left cerebellum | -6 | -84 | -40 |
| Feedback phase, cooperative, MCI > NHC — right precuneus | 2 | -44 | 42 |
| Feedback phase, cooperative, MCI > NHC — right middle frontal gyrus | 34 | 62 | 4 |
| Feedback phase, cooperative, MCI > NHC — right angular gyrus | 60 | -52 | 30 |
| Feedback phase, non-cooperative, MCI < NHC — left middle temporal gyrus | -66 | -32 | -15 |
| Feedback phase, non-cooperative, MCI < NHC — right superior frontal gyrus | 24 | 20 | 51 |
| Decision phase, cooperative, MCI < NHC — right superior frontal gyrus | 32 | 60 | 9 |
| Decision phase, cooperative, MCI < NHC — left inferior frontal gyrus, opercular | -56 | 20 | 38 |
| Decision phase, non-cooperative, MCI < NHC — left inferior frontal gyrus, triangular | -40 | 42 | 4 |
| Decision phase, non-cooperative, MCI < NHC — right middle frontal gyrus | 22 | 50 | 4 |
| PE-modulated activation, cooperative, MCI > NHC — right fusiform | 18 | -62 | -3 |
| PE-modulated activation, non-cooperative, MCI < NHC — right superior frontal gyrus | 10 | 8 | 69 |
| PE-modulated PPI (right SFG seed), non-cooperative, MCI < NHC — right superior temporal gyrus | 60 | -42 | 8 |
| PE-modulated PPI (right SFG seed), non-cooperative, MCI < NHC — right cerebellum | 14 | -75 | -28 |
| covariate, non-cooperative, MCI < NHC — right calcarine (labeled left calcarine in the text, coordinate is right-sided) | 20 | -81 | 15 |
| Learning rate (bad) covariate, non-cooperative, MCI < NHC — left middle frontal gyrus | -44 | 36 | 27 |
| Supplementary RT-control analysis (Table S2) — right precuneus | 3 | -44 | 44 |
| Supplementary RT-control analysis (Table S2) — right middle frontal gyrus | 30 | 62 | 2 |
| Supplementary RT-control analysis (Table S2) — left superior frontal gyrus | -20 | 15 | 57 |
| Supplementary RT-control analysis (Table S2) — right middle frontal gyrus | 24 | 15 | 52 |
| Supplementary RT-control analysis (Table S2) — right supramarginal gyrus | 48 | -36 | 42 |
| Supplementary RT-control analysis (Table S2) — right superior frontal gyrus | 33 | 60 | 9 |
| Supplementary RT-control analysis (Table S2, did not survive FWE) — right middle frontal gyrus | 22 | 50 | 4 |
| tary RT-control analysis (Table S2, did not survive FWE) — superior frontal gyrus (labeled left, coordinate right-sided) | 10 | 8 | 69 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T, model-based GLM with prediction-error parametric modulators, generalized PPI) plus behavioral testing and a neuropsychological battery

**Population:** clinical/at-risk older adults (mild cognitive impairment) compared with healthy older adult controls; community-recruited, Shenzhen, China (older adults; MCI mean age 67.79 years (SD 6.51), controls mean age 67.22 years (SD 5.44); exact range not reported)

**Sample size:** N = 84 in the final analysis (39 MCI, 45 normal healthy controls) from 89 recruited older adults; 3 excluded for excessive head motion and 2 for not endorsing the partner manipulation. MCI: mean age 67.79 years (SD 6.51), 27 female, 10.53 years education. NHC: mean age 67.22 years (SD 5.44), 31 female, 11.87 years education. All right-handed, recruited from community centers in Shenzhen, China.

**Publication type:** peer-reviewed journal

**Preregistered:** No (the acknowledgements state explicitly: 'This study was not preregistered, and all analyses reported here are described in full in the Methods and supplementary materials.')

**Code / repository:** not reported

**Limitations (from the paper):**

- our computational model was validated indirectly via correlations with neuropsychological and behavioral measures, and future studies should include task-based assessments of affect, motivation, and social cognition to directly map model parameters to psychological constructs
- although our partner manipulation was effective, real human partners may produce more nuanced responses, and future studies could simulate realistic trustee behavior using large-scale behavioral datasets
- our design did not include real-life social functioning measures, and including instruments like the Social Participation Questionnaire, Social Engagement Scale, or Lubben Social Network Scale could clarify how trust deficits in MCI relate to everyday social vulnerability
- given that mood and sleep disorders frequently co-occur with MCI and impair social functioning, future studies should examine how these comorbidities influence trust dynamics

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_mb_mf — MEDIUM. The authors call the model 'belief-based reinforcement learning' but never label it model-based or model-free. The update rule is a delta rule over experienced returns with no forward model of the partner, so I classify it as model-free with a descriptive utility layer; the cross-partner interference term is not a model-based construct either.
- model_class — MEDIUM. Combining prediction error learning with risk-sensitive utility maximization is my synthesis of the two stages of the model; the authors do not use these labels.
- all_models_tested (n_params of the null model) — LOW. The null model is described only as 'a null model that included no learning or social-cognitive structure'; its parameter count and specification are not given anywhere in the main text or supplement.
- coordinates_peak (calcarine and SFG laterality) — LOW. Table 5 and supplementary Table S2 label clusters with positive x coordinates as left hemisphere, contradicting the coordinate itself and in one case the main text. I have reproduced the coordinates as printed and noted the contradiction.
- wc_rule3 — MEDIUM. Simulation is described (200 virtual participants in supplement S3) but only in service of parameter recovery, not as an a priori check that the model generates the behavioral patterns of interest before fitting.
- wc_rule7 — MEDIUM. Model comparison on real data was performed with AIC/BIC, but only against nested reduced versions of the same model and a null model, not against alternative model families.
- effect_size — HIGH for the behavioral values, which are reported directly; no standardized effect size exists for any imaging result.
- social_param — MEDIUM. The authors' mapping of beta onto 'social cognition' is their interpretation and is not supported by any independent validation; I record it but flag it.

---

Study ID `ef277437befea2c8e_s1` · [Open this study on the review website](../index.html#paper/chen2026a)
