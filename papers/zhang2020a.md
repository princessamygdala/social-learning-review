# Zhang et al. (2020)

**A brain network supporting social influences in human decision-making**

Zhang, L., & Gläscher, J. (2020). A brain network supporting social influences in human decision-making. *Science Advances*, *6*(34), eabb4159.

2020 · peer-reviewed journal · [DOI: 10.1126/sciadv.abb4159](https://doi.org/10.1126/sciadv.abb4159) · [code/repository](https://github.com/lei-zhang/SIT)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Others' immediate choices moved decisions and confidence directly, while their accumulated performance was learned as a separate value stream weighted about as heavily as one's own experience, and the two streams appeared in different medial frontal regions. Deviation from group consensus produced its own striatal error signal alongside the reward error, so social influence has both an instantaneous and a slowly learned component with partly separate substrates.

**Research question (LLM generated):** How people combine their own experience with the current choices and the accumulated track record of a live group of co-players.

**Study focus (LLM generated):** Social influence learning; integration of direct experiential learning and social observational learning during group decision-making under uncertainty

**Task description:** Groups of five participants performed a probabilistic reversal learning task connected via intranet in real time; on each trial, participants made an initial choice and confidence bet between two abstract fractals (70/30% reward), observed the four coplayers' choices, could adjust their choice and bet, then observed all outcomes. Reward contingencies reversed every 8-12 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Group; others' choices (instantaneous social influence) and others' reward outcomes (vicarious valuation through cumulative reward history); also self; own reward outcomes (direct learning) |
| Target (learns about) | World; stimulus-reward contingencies (which option is currently rewarding). Also others' reliability/performance (social preference weighting). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β_Vself, β_Vother, γ, bias_C2, β_vdiffC2, β_bet1, β_w.Nagainst, bias_B1, β_vdiffB1, θ, β_withstay, β_againststay, β_withswitch, β_againstswitch (as listed in Table 1; paper states 15 free parameters) |
| θ, social parameter | alpha |
| Y, fit to | Choice behavior (Choice 1, Choice 2, Bet 1, Bet 2 -- all four behavioral outputs simultaneously) |

## Computational level

**Players:** Single agent (participant), multi-target (4 same-gender coplayers in real-time; 185 total across 41 groups)

**Agent constellation:** Group

**Topic (LLM generated):** Norms, conformity and collective influence; Learning strategies, modalities and selection; Modulators and contexts of learning; Uncertainty and change; Conformity and majority influence; Individual versus social learning trade-off; Observational learning; Uncertainty and change

**Agent goal:**

- Prediction: Tracking which of two fractals is currently the 70% rewarding option across reversals occurring every 8-12 trials, updated by one's own reward prediction error and by the coplayers' outcomes.
- Evaluation: Computing an integrated action value from direct valuation (own experience) and vicarious valuation (coplayers' cumulative reward history), and setting a confidence bet that expresses that value; a social prediction error in the putamen tracks the discrepancy with the group.
- Action / policy: Making an initial choice and bet, then deciding whether to switch choice and whether to raise or lower the bet after seeing how many of the four coplayers chose otherwise.

**Partner type:** human (Four real same-gender coplayers performing the identical task simultaneously in adjacent rooms, connected by intranet; 185 participants in 41 groups, with 39 scanned. Participants were explicitly informed about the intranet arrangement and saw the coplayers' photographs.)

**Setting:** lab

**Stimuli:** Abstract fractals (two choice options), portrait photos of coplayers, binary monetary outcomes (20 cents win/loss), confidence bets (1-3)

### Main results and effect sizes

- Social influence on choice: direction x consensus interaction on switch probability (F(1,574) = 55.82, P < 1.0 x 10^-12)
- Social influence on bet: direction x consensus interaction on bet difference (F(1,734) = 4.67, P = 0.031)
- Enhanced Choice 2 accuracy after social information (t(185) = 3.971, P = 1.02 x 10^-4)
- Vself and Vother comparably weighted: beta(Vself) = 0.84, 95% HDI [0.67, 1.01]; beta(Vother) = 0.78, 95% HDI [0.59, 0.97]
- Both Vself (effect = 0.033, P < 1.0 x 10^-5) and Vother (effect = 0.024, P = 0.0014) predicted Choice 1 accuracy
- w.Nagainst correlated with behavioral switch slopes (r = 0.64, P < 1.0 x 10^-21)
- w.Nwith correlated with bet difference slopes (r = 0.33, P < 1.0 x 10^-5)
- vmPFC double dissociation: Vself in vmPFC (beta = 0.1458, P < 1.0 x 10^-5); Vother not in vmPFC (beta = 0.0011, P = 0.9478)
- ACC double dissociation: Vother in ACC (beta = 0.1560, P < 1.0 x 10^-5); Vself not in ACC (beta = 0.0128, P = 0.4394)
- NAcc RPE: positive actual reward (beta = 0.2298, P < 1.0 x 10^-5), negative expected value (beta = -0.0327, P = 0.021)
- lPutamen SPE: positive actual consensus (beta = 0.0363, P = 0.0438), negative expected consensus (beta = -0.0409, P = 0.0123)
- Between-trial social learning: 3-way interaction Choice2 type x direction x consensus on Choice 1 accuracy (F(1,1604) = 16.89, P < 1.0 x 10^-4) and Bet 1 magnitude (F(1,1597) = 5.98, P = 0.0146)

**Effect sizes:**

- Social influence on choice: direction x consensus interaction on switch probability (F(1,574) = 55.82, P < 1.0 x 10^-12)
- Social influence on bet: direction x consensus interaction on bet difference (F(1,734) = 4.67, P = 0.031)
- Enhanced Choice 2 accuracy after social information (t(185) = 3.971, P = 1.02 x 10^-4)
- Vself and Vother comparably weighted: beta(Vself) = 0.84, 95% HDI [0.67, 1.01]; beta(Vother) = 0.78, 95% HDI [0.59, 0.97]
- Both Vself (effect = 0.033, P < 1.0 x 10^-5) and Vother (effect = 0.024, P = 0.0014) predicted Choice 1 accuracy
- w.Nagainst correlated with behavioral switch slopes (r = 0.64, P < 1.0 x 10^-21)
- w.Nwith correlated with bet difference slopes (r = 0.33, P < 1.0 x 10^-5)
- vmPFC double dissociation: Vself in vmPFC (beta = 0.1458, P < 1.0 x 10^-5); Vother not in vmPFC (beta = 0.0011, P = 0.9478)
- ACC double dissociation: Vother in ACC (beta = 0.1560, P < 1.0 x 10^-5); Vself not in ACC (beta = 0.0128, P = 0.4394)
- NAcc RPE: positive actual reward (beta = 0.2298, P < 1.0 x 10^-5), negative expected value (beta = -0.0327, P = 0.021)
- lPutamen SPE: positive actual consensus (beta = 0.0363, P = 0.0438), negative expected consensus (beta = -0.0409, P = 0.0123)
- Between-trial social learning: 3-way interaction Choice2 type x direction x consensus on Choice 1 accuracy (F(1,1604) = 16.89, P < 1.0 x 10^-4) and Bet 1 magnitude (F(1,1597) = 5.98, P = 0.0146)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (reward/punishment from chosen option) [non-social] |
| Target type | world (reward contingencies of abstract fractals) [non-social] |
| Target content | stimulus-outcome associations (which fractal is rewarding) [non-social] |

## Algorithmic level

**Winning model:** M6b: Fictitious RL (direct learning; alpha) + preference-weighted cumulative reward history with decay (social learning; gamma) + instantaneous social influence (w.Nagainst) + Bet 1 on Choice 2 switching. 15 free parameters.Formula: V_t = beta_vself * V_self, t + beta_vother * V_other, t (Choice 1). V_self updated via fictitious RL (both chosen and unchosen). V_other = sum of preference-weighted, exponentially decayed cumulative reward histories of 4 coplayers over last 3 trials, normalized to [-1,1]. Choice 2 switching modeled by logistic regression with value difference, w.Nagainst, and Bet 1. Bets modeled via ordered logistic regression.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** EWA

**Class:** Prediction error learning (direct) + observational/vicarious value tracking (social)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Choice 1 parameters:
- alpha (α): learning rate = 0.43 [0.37, 0.50]- beta_v (β_v): overall value weight = 0.32 [0.22, 0.43]- beta_vself (β_Vself) [S]: weight on direct learning value = 0.84 [0.66, 1.01]- beta_vother (β_Vother) [S]: weight on social learning value = 0.78 [0.60, 0.98]- Choice 2 parameters:
- bias_C2: switching bias = -2.17 [-2.39, -1.96]- beta_vdiffC2: value difference weight = -0.51 [-0.59, -0.43]- beta_bet1: Bet 1 effect = -0.19 [-0.28, -0.11]- beta_against (β_w.Nagainst) [S]: instantaneous social influence = 1.63 [1.37, 1.90]- Bet 1 parameters:
- bias_B1: bet bias = 0.55 [0.46, 0.63]- beta_vdiffB1: value difference on bet = 0.57 [0.50, 0.64]- theta (θ): threshold = 0.54 [0.30, 0.77]- Bet 2 parameters:
- beta_withstay [S] = 0.70 [0.60, 0.80]- beta_againststay [S] = -0.85 [-1.01, -0.68]- beta_withswitch [S] = -1.47 [-1.80, -1.14]- beta_againstswitch [S] = 0.44 [0.19, 0.68]- gamma (γ): decay rate for cumulative reward history (reported as model parameter but fitted value not separately listed in Table 1; constrained [0,1])Note: Preference weights (w_s, t) were fixed, not free (0.75, 0.5, 0.25, 0.25 based on preference order).

**Update rule (LLM generated):**

$$
\delta _{chosen},C2,t = R_t - V_{chosen},C2,t ; \delta _{unchosen},C2,t = -R_t - V_{unchosen},C2,t ; V_{chosen},C2,t+1 = V_{chosen},C2,t + \alpha \delta _{chosen},C2,t ; V_{unchosen},C2,t+1 = V_{unchosen},C2,t + \alpha \delta _{unchosen},C2,t
$$

**Social term (LLM generated):**

$$
V_{other},t+1(A) = \Sigma _{s=1}^{K_A} \Sigma _{t=T-2}^{T} w_{s,t} \gamma ^{T-i} R_{s,i}, K_A = 0,1,,4 ; V_{other},t+1(B) = \Sigma _{s=1}^{4-K_A} \Sigma _{t=T-2}^{T} w_{s,t} \gamma ^{T-i} R_{s,i}
$$

**Social parameter(s):** beta_vother (β_Vother): weight on vicarious value from social learning (mean = 0.78); beta_against (β_w.Nagainst): effect of preference-weighted dissenting social information on choice switching (mean = 1.63); beta_withstay/beta_againststay/beta_withswitch/beta_againstswitch: effects of confirming/dissenting social information on bet adjustments

**Social parameter, fitted value:** alpha = 0.43 (range 0.37–0.50)

### Model comparison

- | Model | Family | n_params | LOOIC (relative) | BMA Weight |
- |

**Comparison metric:** LOOIC (Leave-One-Out Information Criterion) + Bayesian Model Averaging with Bayesian bootstrap (BMA weight of 0.998 for M6b)

**Fitting method:** Individual-level fit within hierarchical Bayesian framework (HBA using Stan/HMC; 4 MCMC chains, 1000 warmup + 1000 sampling iterations each)

**Fitted data:** Choice behavior (Choice 1, Choice 2, Bet 1, Bet 2 -- all four behavioral outputs simultaneously)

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
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors from computational model) + PPI (psychophysiological interaction) + PhiPI (physio-physiological interaction)

**Analysis type:** both (SVC for value contrasts Vself/Vother; whole-brain TFCE FWE for RPE, social information, switch/stay, and all connectivity analyses)

**Contrasts:**

- Vself, chosen: positive parametric modulation in vmPFC (SVC, P < 0.05 TFCE)
- Vother, chosen: positive parametric modulation in ACC (SVC, P < 0.05 TFCE)
- RPE: bilateral VS/NAcc (whole-brain TFCE FWE P < 0.05)
- w.Nagainst: rTPJ, lTPJ, ACC/pMFC, bilateral aINS, FPC (whole-brain TFCE FWE P < 0.05)
- SwSt (switch > stay): bilateral dlPFC, ACC, left thalamus (whole-brain TFCE FWE P < 0.05)
- StSw (stay > switch): vmPFC (whole-brain TFCE FWE P < 0.05)
- PPI rTPJ ~ SwSt: left putamen (whole-brain TFCE FWE P < 0.05
- SPE signal)
- PhiPI rTPJ ~ dlPFC: vmPFC, ACC (whole-brain TFCE FWE P < 0.05)
- PhiPI vmPFC ~ ACC: mPFC (whole-brain TFCE FWE P < 0.05)

**Key regions:** Direct learning value (Vself) in vmPFC; social learning value (Vother) in ACC; RPE in bilateral NAcc; social prediction error (SPE) in left putamen (via PPI with rTPJ); instantaneous social information in rTPJ; choice switching in bilateral dlPFC; integration of value signals in mPFC (PhiPI vmPFC-ACC).

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, ACC, striatum, TPJ, dmPFC, insula, dlPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| vmPFC (BA11) [Vself] | 4 | 46 | -14 |
| ACC (BA32) [Vother] | 2 | 10 | 36 |
| left VS/NAcc (BA48) [RPE] | -10 | 8 | -10 |
| right VS/NAcc (BA52) [RPE] | 12 | 10 | -12 |
| vmPFC (BA10) [RPE] | -10 | 62 | 2 |
| rTPJ (BA39) [w.Nagainst] | 50 | -60 | 34 |
| lTPJ (BA39) [w.Nagainst] | -48 | -62 | 30 |
| ACC/pMFC (BA8) [w.Nagainst] | 4 | 28 | 44 |
| left aINS (BA13) [w.Nagainst] | -30 | 18 | -14 |
| right aINS (BA13/47) [w.Nagainst] | 32 | 24 | -10 |
| FPC (BA10) [w.Nagainst] | 22 | 60 | 18 |
| Frontal-mid L (BA10) [w.Nagainst] | -26 | 50 | 16 |
| right Fusiform (BA37) [w.Nagainst] | 30 | -68 | -12 |
| left dlPFC (BA10) [SwSt] | -32 | 48 | 16 |
| right dlPFC (BA9) [SwSt] | 26 | 42 | 32 |
| ACC (BA8) [SwSt] | -4 | 16 | 44 |
| left Thalamus (BA50) [SwSt] | -12 | -18 | 10 |
| left Lingual (BA19) [SwSt] | -24 | -68 | -10 |
| left su. Occip. (BA19) [SwSt] | 28 | -78 | 20 |
| left su. Parietal (BA7) [SwSt] | -26 | -48 | 50 |
| vmPFC (BA11) [StSw] | 6 | 46 | -16 |
| left mid. Temporal (BA22) [StSw] | -62 | -28 | 6 |
| right rol. Oper. (BA6) [StSw] | 58 | 2 | 8 |
| mPFC (BA32) [PhiPI vmPFC~ACC] | 10 | 40 | 10 |
| l-Caudate (BA48) [PhiPI vmPFC~ACC] | -10 | 4 | 20 |
| r-Insula (BA13) [PhiPI vmPFC~ACC] | 38 | 6 | 4 |
| l-putamen (BA49) [PPI rTPJ~SwSt] | -20 | 12 | -4 |
| l-su.Pra. (BA40) [PPI rTPJ~SwSt] | -56 | -34 | 36 |
| l-Thalamus (BA50) [PPI rTPJ~SwSt] | -6 | -14 | 10 |
| vmPFC (BA10) [PhiPI rTPJ~dlPFC] | 0 | 48 | -12 |
| ACC (BA24) [PhiPI rTPJ~dlPFC] | 0 | 0 | 40 |
| r-Insula (BA13) [PhiPI rTPJ~dlPFC] | 44 | 6 | -10 |
| l-Insula (BA13) [PhiPI rTPJ~dlPFC] | -46 | 8 | -8 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI / behavioral

**Population:** healthy adults (18–37)

**Sample size:** N = 185 (95 female; mean age 25.56 +/- 3.98; range 18-37); 39 fMRI (20 female; mean age 25.59 +/- 3.51; range 20-37), 146 behavioral only. 20 of original 205 excluded (switched once or never). Additional non-social control study: N = 36 (19 female; mean age 23.61 +/- 3.42; range 19-34).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** [https://github.com/lei-zhang/SIT](https://github.com/lei-zhang/SIT)

**Limitations (from the paper):**

- Connectivity analyses assess correlation rather than directionality
- establishing causal accounts using brain stimulation or pharmacological manipulations would be a promising future avenue
- model space is not exhaustive, particularly did not test Bayesian models that track more complex task dynamics
- no significant neural correlates for post-decision confidence (bets), possibly due to temporal proximity of choice and bet cues creating collinear regressors
- response time not recorded, which might help dissociate confidence from valuation

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | parametric; source+target |
| Neural | dissociated |

## Fields flagged low or medium confidence

- gamma (decay rate) fitted value not reported in Table 1 parameter summary -- only alpha is listed as constrained [0,1] along with gamma; MEDIUM confidence on exact fitted gamma value. Rule 3 WC scored Partial -- MEDIUM confidence, PPCs are post-hoc simulations, not pre-data simulations.

---

Study ID `aa2845674ac4d1137_s1` · [Open this study on the review website](../index.html#paper/zhang2020a)
