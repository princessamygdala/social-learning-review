# Bos et al. (2013), Study 1 of 2

**Neural correlates of reinforcement learning and social preferences in competitive bidding**

van den Bos, W., Talwar, A., & McClure, S. M. (2013). Neural correlates of reinforcement learning and social preferences in competitive bidding. *The Journal of Neuroscience*, *33*(5), 2137–2146. https://doi.org/10.1523/JNEUROSCI.3095-12.2013

2013 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.3095-12.2013](https://doi.org/10.1523/JNEUROSCI.3095-12.2013)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: Study 1 · [Study 2](vandenbos2013b.md)

Tags: fMRI / hyperscanning · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Bidding was learned by reinforcement over a strategy parameter, and accounting for choices required a value placed on winning and a cost placed on losing over and above the money at stake. Those social terms tracked temporoparietal and insular responses and their coupling with ventromedial prefrontal cortex, indicating that the winner's curse partly reflects social outcomes being priced into the value that drives learning.

**Research question (LLM generated):** Whether overbidding in competitive auctions reflects a learned bidding strategy shaped by social preferences for winning and against losing.

**Study focus (LLM generated):** competitive bidding / learning a bidding strategy against real rivals (winner's curse, social preferences for winning and losing)

**Task description:** Groups of five participants were scanned simultaneously while playing 40 rounds of a first-price sealed-bid common-value auction; each round they saw a private noisy estimate of a novel item's value plus the error bound and submitted a bid by adjusting digits. Only the winner was shown the item's true value and their revenue (x0 - b), while non-winners saw only the winner's photograph.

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

**Agent constellation:** Group (Five participants are scanned simultaneously and bid against each other in the same sealed-bid auction rounds; multiple others are involved simultaneously with no explicit network/graph structure manipulated.)

**Topic (LLM generated):** Social exchange; Competition; Motivation and social value orientation [medium confidence]

**Agent goal:**

- Prediction: Predicting the expected outcome (revenue plus social utility) of bidding with a given bid factor, generating the trial-by-trial prediction errors that tracked striatal and vmPFC activity.
- Evaluation: Integrating monetary revenue with the intrinsic value of winning (delta_win) and the disvalue of losing (delta_loss) into a single utility for each bid factor.
- Action / policy: Selecting how much to shade the bid below the private value estimate, i.e. choosing the bid factor on each of 40 auction rounds.

**Partner type:** human (Four other real participants, scanned simultaneously in separate scanners and identified by photograph when they won a round.)

**Setting:** lab

**Stimuli:** Novel flower images (auction items), monetary unit values, personal value estimates with error terms, winner identification photos

### Main results and effect sizes

- The main experiment had participants play 40 rounds of a five-player common-value auction while being scanned, believing they were bidding against the other four people in the building (47 volunteers, all male, mean age 23.4; 7 excluded for not believing the deception; group-level model fitting used 25 participants' bids and individual parameters were estimated for the 22 with usable imaging data)
- Bidding was learned by reinforcement: trial-by-trial monetary wins and losses correlated with changes in the bid factor (r = 0.46, p < 0.01) and with the magnitude of those gains and losses (r = 0.52), but asymmetrically, since losses incurred while winning the auction produced almost no change in bidding
- The winner's curse persisted: participants bid well above optimal on the first round (t(21) = 3.90) and, with repeated play, declined only to an asymptote around kappa = 0.4 rather than to the Nash equilibrium of zero
- The reinforcement-learning model included two parameters for the utility of winning and losing an auction independent of money, and both were significantly greater than zero (rho_win mean 2.40, SE 0.35; rho_loss mean 0.49, SE 0.11, p < 0.01; alpha = 0.138, m = 10); Bayesian model comparison favored the full model over models with either or both removed (AIC 5181.0 versus 5531.1, 7560.9 and 7917.9), and a likelihood ratio test rejected a null model for every subject (D4 >= 189.4)
- The two parameters were uncorrelated across subjects (r = 0.07, p = 0.8) and captured independent dynamics: changes in bidding after winning were predicted by rho_win (b = 0.43, t(18) = 2.44, p < 0.02) and not rho_loss, while changes after not winning were predicted by rho_loss (b = 0.32, t(18) = 2.55, p < 0.01) and not rho_win; neither parameter correlated with the corresponding prediction error, so they are not proxies for reward sensitivity
- Model-derived prediction errors correlated with activity in bilateral striatum (caudate head, MNI -6, 3, 0; Z = 6.45) and ventromedial prefrontal cortex (-3, 54, -12; Z = 6.37)
- Winning versus not winning engaged right temporoparietal junction (54, -57, 33; Z = 5.05) and posterior cingulate (4, -60, 35), while not winning engaged bilateral anterior insula (-30, 27, 0 and 45, 18, -9), dorsal anterior cingulate (3, 18, 48) and right postcentral gyrus; prediction-error responses in TPJ were predicted by rho_win alone (b = 0.55, t(19) = 3.94, p < 0.002) and in anterior insula by rho_loss alone (b = 0.52, t(18) = 2.83, p < 0.01), with dACC showing no relationship
- Psychophysiological interaction analyses showed TPJ-VMPFC coupling increased after winning (t(21) = 3.11) and insula-VMPFC coupling after not winning (t(21) = -2.94), with the same pattern for striatum and none for VMPFC-striatum, and the strength of that coupling tracked both the social preference parameters (TPJ-VMPFC with rho_win r = 0.61; insula-VMPFC with rho_loss r = 0.45; TPJ-striatum r = 0.60; insula-striatum r = 0.44) and the individual degree of overbidding (r = 0.59, 0.51, 0.55 and 0.51)
- This provides a mechanism by which social preferences bias bidding toward financially costly choices: regions carrying social information modulate the value regions that update the bidding strategy Correction: the description here imports the adjunct behavioral experiment. The scanned auctions had five real participants bidding against one another; the all-male sample and the deception with simulated rivals belong to the online experiment recorded as Study 2. [corrected 2026-09-30]

**Effect sizes:**

- r = 0.46, p < 0.01; r = 0.52; t(21) = 3.90; rho_win mean 2.40, SE 0.35; rho_loss mean 0.49, SE 0.11, p < 0.01; alpha = 0.138, m = 10; r = 0.07, p = 0.8; b = 0.43, t(18) = 2.44, p < 0.02; b = 0.32, t(18) = 2.55, p < 0.01; caudate head, MNI -6, 3, 0; Z = 6.45; -3, 54, -12; Z = 6.37; 54, -57, 33; Z = 5.05; b = 0.55, t(19) = 3.94, p < 0.002; b = 0.52, t(18) = 2.83, p < 0.01; t(21) = 3.11; t(21) = -2.94; TPJ-VMPFC with rho_win r = 0.61; insula-VMPFC with rho_loss r = 0.45; TPJ-striatum r = 0.60; insula-striatum r = 0.44; r = 0.59, 0.51, 0.55 and 0.51

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary revenue from auction) [non-social] |
| Target type | world (optimal bid strategy / bid factor) [non-social] |
| Target content | action/policy (bidding strategy) [non-social] |

## Algorithmic level

**Winning model:** Reinforcement learning over bid factors with socially biased reward: U = (x0 - b) + omega_win if winner, -omega_loss otherwise; prediction error delta = U - V with counterfactual updating over unsampled bid factors, distance-scaled effective learning rate eta, and softmax temperature m. Group-level best fit omega_win = 2.40, omega_loss = 0.49, eta = 0.138, m = 10; individual omega_win/omega_loss then re-fitted for the 22 imaging participants. Full model beat reduced models (AIC 5181.0 / BIC 5185.4 vs 5531.1, 7560.9, 7917.9 for no-omega_win, no-omega_loss and neither)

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
U_i = x_0 − b_i + ρ_win if the i-th subject is the winner, −ρ_loss otherwise (Eq. 5, p. 2139): 'social factors create value for winning and losing that is independent of the monetary outcomes of the task'; group fit ρ_win = 2.40, ρ_loss = 0.49, α = 0.138, m = 10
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

**Key regions:** VS, caudate, striatum, vmPFC, mPFC, dACC, ACC, TPJ, insula, AI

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

**Study design:** experiment (five-player common-value auction (winning vs losing outcomes); real vs simulated opponents in the control study)

**Field of study:** Neuroscience

**Method:** fMRI (hyperscanning — 5 simultaneous scanners) + behavioral (separate single-player online experiment)

**Population:** healthy adults (M=28.56)

**Sample size:** N = 25 for behavioral analyses (13 male, 12 female; mean age 28.56, SD 7.28; Baylor College of Medicine); 22 of the 25 usable for imaging (11 male, 11 female) after the scanner failed to start in sync for 3 participants

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Individual beta_win and beta_loss estimates correlated with right TPJ and anterior insula activity respectively and with self-reported social (not monetary) motivations; they also predicted trial-to-trial bid changes after wins and losses.)

**Code / repository:** not reported

**Limitations (from the paper):**

- We have only begun to understand what is bound to be a number of complex factors that determine the impact of social values on competitive economic decisions"
- TPJ activity is not exclusively related to social cognition — also associated with reorientation of attention to salient stimuli
- anterior insula activation may reflect both socio-emotional processing and need for strategy change (not purely social)
- individual differences in depth of processing (theory of mind) may play a role in different auction types but were not modeled here.

**Future directions (from the paper):**

- Another way of manipulating competitive motivations suggested by the current model would be to temporarily inhibit or excite the TPJ with techniques like transcranial magnetic stimulation.
- An interesting avenue for future research would be the development of experiments and computational models that could investigate the putative roles of both social preferences and depth of processing in strategic behavior.
- We have only begun to understand what is bound to be a number of complex factors that determine the impact of social values on competitive economic decisions.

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

Study ID `aa7d5ff60fbdb2268_s1` · [Open this study on the review website](../index.html#paper/vandenbos2013a)
