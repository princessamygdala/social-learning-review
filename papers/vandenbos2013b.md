# van den Bos et al. (2013), Study 2 of 2

**Neural correlates of reinforcement learning and social preferences in competitive bidding**

van den Bos, W., Talwar, A., & McClure, S. M. (2013). Neural correlates of reinforcement learning and social preferences in competitive bidding. *The Journal of Neuroscience*, *33*(5), 2137–2146. https://doi.org/10.1523/JNEUROSCI.3095-12.2013

2013 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.3095-12.2013](https://doi.org/10.1523/JNEUROSCI.3095-12.2013)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](vandenbos2013a.md) · Study 2

Tags: fMRI / hyperscanning · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** In an independent sample playing simulated rivals, the parameters for valuing winning and disliking losing tracked self-reported social motivations but not monetary ones. The contribution is validation: it supports treating those terms as genuine social preferences rather than as flexible components that happen to improve fit.

**Research question (LLM generated):** Whether the fitted social preference parameters correspond to what participants themselves say motivates them in competitive bidding.

**Study focus (LLM generated):** validating the social-preference parameters: competitive bidding against simulated opponents linked to self-reported social vs monetary motivation

**Task description:** An independent sample played 70 rounds of an online five-player common-value auction, believing the other four bidders were people seated elsewhere in the building when in fact they were simulated by the RL model using the imaging study's best-fitting parameters. Afterwards participants completed a 10-item questionnaire rating how winning, losing, and other players' outcomes made them feel, yielding separate monetary and social motivation factors.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self and others; monetary outcome (revenue) and social outcome (winning/losing the auction relative to competitors) |
| Target (learns about) | World/self; optimal bidding strategy (bid factor) in competitive auction |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | ω_win, ω_loss, η (learning rate), m (softmax temperature) |
| θ, social parameter | σ_win |
| Y, fit to | choice behavior (bid factors across 40 rounds) |

## Computational level

**Players:** Multi-agent (5 simultaneous players per group), competitive

**Agent constellation:** Group

**Topic (LLM generated):** Social exchange; Competition; Motivation and social value orientation [medium confidence]

**Agent goal:**

- Prediction: Predicting the expected payoff of each candidate bid factor against the (simulated) field of four rivals.
- Evaluation: Weighing the intrinsic utility of winning and disutility of losing an auction against monetary revenue, the two components subsequently related to self-reported social and monetary motivation factors.
- Action / policy: Choosing a bid (bid factor) on each of 70 rounds.

**Partner type:** artificial (The four co-bidders were simulated by the reinforcement learning model using the best-fitting parameters from the imaging study; participants were told the others were seated elsewhere in the building, and the 7 of 47 who reported disbelief at debriefing were excluded.)

**Setting:** lab

**Stimuli:** Novel flower images (auction items), monetary unit values, personal value estimates with error terms, winner identification photos

### Main results and effect sizes

- The adjunct behavioral experiment used an independent group (n = 40) playing an online five-player common-value auction against simulated opponents, run to test directly whether the rho_win and rho_loss parameters reflect social preferences rather than some other source of utility
- Participants again bid consistently above optimal (mean kappa = 0.49, SD = 0.22, t(39) = 14.3) and incurred an overall net loss of 22.70 monetary units (SD = 22.30) over the experiment, replicating the winner's curse outside the scanner
- Model fitting returned parameter estimates in the same range as the imaging experiment (rho_win = 0.94, rho_loss = 0.59, alpha = 0.178, m = 9.5)
- A ten-item attitude questionnaire yielded two uncorrelated factors, one concerning monetary outcomes and one concerning the social impact of winning or losing relative to the other players (Cronbach's alpha = 0.66 and 0.79; Spearman's rho between factors = -0.08, p = 0.65)
- Both model parameters correlated with the social factor (rho_win Spearman's rho = 0.37, p < 0.02; rho_loss rho = -0.46, p < 0.003) and neither with the monetary factor (rho = -0.18, p = 0.26 and rho = -0.26, p = 0.08)
- Post hoc comparison confirmed the correlations with the social factor were significantly larger than those with the money factor (z = 2.88 and z = 3.11, both p < 0.001), which is the paper's validation that the two utility parameters capture social rather than monetary motivation

**Effect sizes:**

- mean kappa = 0.49, SD = 0.22, t(39) = 14.3; SD = 22.30; rho_win = 0.94, rho_loss = 0.59, alpha = 0.178, m = 9.5; Cronbach's alpha = 0.66 and 0.79; Spearman's rho between factors = -0.08, p = 0.65; rho_win Spearman's rho = 0.37, p < 0.02; rho_loss rho = -0.46, p < 0.003; rho = -0.18, p = 0.26 and rho = -0.26, p = 0.08; z = 2.88 and z = 3.11, both p < 0.001

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary revenue from auction) [non-social] |
| Target type | world (optimal bid strategy / bid factor) [non-social] |
| Target content | action/policy (bidding strategy) [non-social] |

## Algorithmic level

**Winning model:** Same RL model with social utility terms; best-fitting parameters omega_win = 0.94, omega_loss = 0.59, eta = 0.178, m = 9.5. Individual omega_win and omega_loss correlated with the questionnaire's SOCIAL factor (Spearman rho = 0.37 and rho = -0.46) but not the monetary factor (rho = -0.18, rho = -0.26); the difference between the social and monetary correlations was significant (z = 2.88 and z = 3.11). Mean bid factor 0.49 (SD 0.22, t(39) = 14.3), i.e. persistent overbidding, with a net loss of -22.70 MU (SD 22.30)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning with social preference bias

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- σ_win [S]: intrinsic utility of winning the auction independent of monetary outcome; group mean = 2.40, SE = 0.35
- σ_loss [S]: intrinsic disutility of not winning the auction; group mean = 0.49, SE = 0.11
- α: learning rate; group estimate = 0.138
- m: softmax temperature (inverse); group estimate = 10

**Update rule (LLM generated):**

$$
V(\kappa ) \leftarrow  V(\kappa ) + \alpha _{\kappa }\delta (\kappa )
$$

**Social term (LLM generated):**

```text
U_i = x_0 − b_i + ρ_win if the i-th subject is the winner, −ρ_loss otherwise (Eq. 5, p. 2139); best fit for this experiment ρ_win = 0.94, ρ_loss = 0.59, α = 0.178, m = 9.5 (Results)
```

**Social parameter(s):** σ_win — intrinsic utility added to reward when winning the auction (social preference for winning); σ_loss — intrinsic negative utility when losing the auction (social aversion to losing)

**Social parameter, fitted value:** σ_win = 2.40 (SD = 0.35)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full RL model (σ_win + σ_loss) | RL | 4 | AIC = 5181.0, BIC = 5185.4 |
| RL no σ_win | RL | 3 | AIC = 5531.1, BIC = 5534.5 |
| RL no σ_loss | RL | 3 | AIC = 7560.9, BIC = 7564.1 |
| RL no σ_win or σ_loss | RL | 2 | AIC = 7917.9, BIC = 7920.0 |

**Comparison metric:** AIC, BIC (Bayesian model comparison)

**Fitting method:** group-level-fit (simplex optimization minimizing sum-squared error between average model simulations over 10,000 runs and average subject behavior; then individual σ_win and σ_loss estimated with group α and m fixed)

**Fitted data:** choice behavior (bid factors across 40 rounds)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) + PPI (psychophysiological interaction connectivity analysis)

**Analysis type:** both (whole-brain analysis for main contrasts at p < 0.05 FWE, k > 10; followed by ROI analyses using MarsBar for TPJ/AI connectivity and parameter estimate extraction)

**Contrasts:**

- PE regressor (trial-by-trial prediction errors from RL model) → striatum, VMPFC (Z = 6.45, 6.37
- p < 0.05 FWE)
- Win > not-win → right TPJ (Z = 5.05
- p < 0.05 FWE)
- Not-win > win → bilateral AI (Z = 5.74, 5.78), dACC/pre-SMA (Z = 5.95
- p < 0.05 FWE)
- PPI: TPJ-VMPFC connectivity (win > not-win
- t(21) = 3.11, p < 0.01)
- PPI: AI-VMPFC connectivity (not-win > win
- t(21) = −2.94, p < 0.01)
- PPI: TPJ-Str connectivity (win > not-win
- t(21) = 2.83, p < 0.02)
- PPI: AI-Str connectivity (not-win > win
- t(21) = 2.744, p < 0.03)

**Key regions:** Prediction error signals in ventral striatum (caudate head) and VMPFC; social value of winning in right TPJ; social cost of losing in bilateral anterior insula and dACC; social value signals integrated in VMPFC and striatum via PPI connectivity with TPJ (winning) and AI (losing).

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, TPJ, PCC/precuneus, insula

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| VMPFC | −3 | 54 | −12 |
| Ventral striatum (caudate head) | −6 | 3 | 0 |
| Right TPJ | 54 | −57 | 33 |
| Posterior cingulate cortex | 4 | −60 | 35 |
| Left anterior insula | −30 | 27 | 0 |
| Right anterior insula | 45 | 18 | −9 |
| dACC | 3 | 18 | 48 |
| Right postcentral gyrus | 59 | −24 | 44 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI / hyperscanning / online / behavioral

**Population:** healthy adults (M=28.56)

**Sample size:** N = 40 analyzed (47 volunteers recruited at Stanford University, all male, mean age 23.4, SD 7.28; 7 excluded at debriefing for stating they did not believe they were playing real people). Independent of the fMRI sample - no shared participants.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- We have only begun to understand what is bound to be a number of complex factors that determine the impact of social values on competitive economic decisions"
- TPJ activity is not exclusively related to social cognition — also associated with reorientation of attention to salient stimuli
- anterior insula activation may reflect both socio-emotional processing and need for strategy change (not purely social)
- individual differences in depth of processing (theory of mind) may play a role in different auction types but were not modeled here.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: social |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- wc_3 (MEDIUM): Simulations were run to fit data and demonstrate model behavior, but it is unclear whether simulations were conducted before data collection for experimental design purposes
- wc_8 (MEDIUM): Visual comparison of model-predicted and observed bid factors shown, plus likelihood ratio test; classified as Partial rather than full posterior predictive check
- ecological_validity (MEDIUM): Judgment based on task features described in the paper

## Task figure

![Task figure](../task_figures/aa7d5ff60fbdb2268.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aa7d5ff60fbdb2268_s2` · [Open this study on the review website](../index.html#paper/vandenbos2013b)
