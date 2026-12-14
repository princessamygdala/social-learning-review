# Wang et al. (2026)

**Frequency-specific prefrontal inter-brain synchrony and reinforcement learning signatures differentiate cooperative and competitive risky decision-making: An fNIRS hyperscanning study**

Wang, M., Xu, S., & Ball, L. J. (2026). Frequency-specific prefrontal inter-brain synchrony and reinforcement learning signatures differentiate cooperative and competitive risky decision-making: An fNIRS hyperscanning study. NeuroImage, 333, 121942. https://doi.org/10.1016/j.neuroimage.2026.121942

2026 · peer-reviewed journal · [DOI: 10.1016/j.neuroimage.2026.121942](https://doi.org/10.1016/j.neuroimage.2026.121942)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), hyperscanning · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether reinforcement-learning parameters can serve as computational markers of adaptation to a cooperative versus a competitive social context, and how frequency-specific prefrontal inter-brain synchrony relates to those parameters and to decision performance.

**Study focus (LLM generated):** cooperation vs competition learning; how the social incentive context (cooperative shared payoff vs competitive winner-takes-bonus) shapes reinforcement learning of deck values in a turn-based dyadic Iowa Gambling Task, linked to frequency-specific prefrontal inter-brain synchrony

**Task description:** Two previously unacquainted female participants sat side by side and alternated, trial by trial, between decision-maker and observer roles in a 200-trial (10 blocks x 20 trials) Iowa Gambling Task in which the decision-maker drew a card from one of four decks (two bad, two good) and received a monetary gain or loss, with payoffs independent for each member. Cooperative dyads were told they shared earnings and a joint bonus (0-70 CNY split equally) and saw the dyad's cumulative earnings on the feedback screen; competitive dyads kept separate earnings, saw both members' separate cumulative earnings, and the member with higher earnings took the entire 35 CNY bonus.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | self and other (partner), joint: monetary gain/loss outcomes of own and partner's alternating card draws (world outcomes), plus cumulative-earnings feedback (dyad total or separate totals) |
| Target (learns about) | world: expected value and win frequency of four card decks (non-social target); the social manipulation is the cooperative vs competitive incentive context |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_rew, alpha_pun, K, beta_F (beta_fre), beta_P (beta_per) |
| Y, fit to | choice behavior (deck choices of the dyad across the 200-trial joint sequence) |

## Computational level

**Players:** Multi-agent (dyad of two previously unacquainted female participants), symmetric turn-taking (decision-maker/observer roles alternate every trial); between-dyad manipulation of cooperative (n = 30 dyads) vs competitive (n = 30 dyads) incentive context

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Social exchange; Modulators and contexts of learning; Cooperation, collaboration and coordination; Competition; Social presence and audience [medium confidence]

**Agent goal:**

- Prediction: Predicting the expected value and the expected win frequency of each of the four card decks from experienced gains and losses (ORL model: EV updated with separate gain and loss learning rates, plus expected frequency and perseverance terms)
- Evaluation: Evaluating each deck's overall value as a weighted combination of expected value, win frequency (beta_fre) and choice persistence (beta_per), the weights differing between cooperative and competitive dyads
- Action / policy: Choosing which of the four decks to draw from on each of one's own 100 decision trials so as to maximize cumulative earnings (dyad or individual)

**Partner type:** human (A real, previously unacquainted female co-participant seated side by side; the two alternated decision-maker and observer roles trial by trial)

**Setting:** lab

**Stimuli:** four card decks on a shared monitor, monetary gain/loss feedback (CNY-denominated points), cumulative-earnings display (dyad total in cooperation; separate totals in competition), grey arrow indicating whose turn it is

### Main results and effect sizes

- Competitive dyads earned significantly more than cooperative dyads (GROUP main effect on cumulative earnings, eta-squared-p = 0.620); net scores did not differ by group (eta-squared-p = 0.024); earnings and net scores rose across blocks (eta-squared-p = 0.083 and 0.107).
- The Outcome Representation Learning (ORL) model fit best among five IGT models (EV, PVL-delta, ORL, VPP, VSE): ORL beat the runner-up VSE by delta-AIC = 133.487, delta-BIC = 133.487, delta-F = 107.446; Bayesian random-effects group comparison gave ORL the highest estimated model frequency (> 0.30) with approximate exceedance probabilities of 0.6-0.8 across the three metrics.
- Cooperative dyads had a higher win-frequency weight (beta_fre) than competitive dyads (t = 2.101, d = 0.543); no other ORL parameter differed by group (only beta_fre reported as tested).
- Inter-brain synchrony (IBS): in FOI2 (0.340-0.381 Hz) frontopolar channels CH12, CH20, CH21 (BA10) showed higher IBS in competitive than cooperative dyads (eta-squared-p = 0.138, 0.146, 0.139); GROUP x STAGE interactions at CH6 (BA9 DLPFC, FOI2; eta-squared-p = 0.176) and CH4 (BA9 DLPFC, FOI4 0.015-0.017 Hz; eta-squared-p = 0.169), with competitive dyads showing higher IBS during decision-making than feedback; all effects survived 1000 permutation tests.
- Granger causality at CH4: coupling stronger during decision-making than feedback (eta-squared-p = 0.047) and observer-to-decision-maker coupling during decision-making stronger than decision-maker-to-observer coupling during feedback (eta-squared-p = 0.036).
- Brain-model correlations: across all 60 dyads, alpha_rew correlated negatively with CH21 (FPC, FOI2) IBS during decision-making (r = -0.284) and feedback (r = -0.281); cumulative earnings correlated positively with CH4 (DLPFC, FOI4) IBS (r = 0.296 decision, r = 0.293 feedback); net score correlated negatively with CH21 IBS during feedback (r = -0.255). In competitive dyads alpha_rew correlated with CH21 IBS (r = -0.513, -0.499) and with earnings (r = -0.447); perseveration (beta_per) correlated negatively with net score (r = -0.374); CH21 feedback IBS and beta_per r = 0.344 (marginal). In cooperative dyads CH4 (FOI4) IBS correlated positively with earnings (r = 0.427, 0.424) and CH20/CH21 (FOI2) IBS negatively with net scores (r = -0.456, -0.427, -0.380, -0.408).

**Effect sizes:**

- eta-squared-p = 0.620 (group difference in cumulative earnings); eta-squared-p = 0.083 (block, earnings); eta-squared-p = 0.107 (block, net score); Cohen's d = 0.543 (beta_fre, cooperation > competition); eta-squared-p = 0.176 (CH6 FOI2 group x stage), 0.169 (CH4 FOI4 group x stage), 0.138 / 0.146 / 0.139 (CH12 / CH20 / CH21 FOI2 group main effect); eta-squared-p = 0.047 and 0.036 (Granger causality stage and stage x direction); correlations r = -0.284 to -0.513 (alpha_rew vs FPC CH21 IBS), r = 0.293 to 0.427 (earnings vs DLPFC CH4 IBS), r = -0.255 to -0.456 (net score vs FPC IBS), r = -0.374 (beta_per vs net score, competitive); model comparison delta-AIC = 133.487, delta-BIC = 133.487, delta-F = 107.446 (ORL vs VSE); predictive accuracy of ORL 0.477 +/- 0.014 (fitted) and 0.319 +/- 0.010 (simulated); exceedance probability 0.6-0.8 for ORL

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own chosen deck's gain/loss on own trials) AND Source type (social): other (partner's chosen deck and its gain/loss, observed on the partner's alternating trials; the dyad-level model pools both into one value update) - mark as **joint** because the 200-trial choice sequence fed to the model is jointly produced by the two dyad members; Source content (non-social): outcome (monetary gain/loss per card draw; in the cooperative condition the feedback screen shows the dyad's cumulative earnings, in the competitive condition each member's separate cumulative earnings). Learning about: Target type (non-social): world (four decks with fixed block-level expected values: two disadvantageous, two advantageous); Target content (non-social): outcome (expected value, win frequency and choice persistence value of each deck). Social context, not social target: cooperation vs competition is manipulated between dyads through instructions, bonus allocation rule and feedback display; the model contains no parameter that references the partner. [non-social] |
| Source content | outcome (monetary gain/loss per card draw; in the cooperative condition the feedback screen shows the dyad's cumulative earnings, in the competitive condition each member's separate cumulative earnings). Learning about: Target type (non-social): world (four decks with fixed block-level expected values: two disadvantageous, two advantageous); Target content (non-social): outcome (expected value, win frequency and choice persistence value of each deck). Social context, not social target: cooperation vs competition is manipulated between dyads through instructions, bonus allocation rule and feedback display; the model contains no parameter that references the partner. [non-social] |
| Target type | world (four decks with fixed block-level expected values: two disadvantageous, two advantageous); Target content (non-social): outcome (expected value, win frequency and choice persistence value of each deck). Social context, not social target: cooperation vs competition is manipulated between dyads through instructions, bonus allocation rule and feedback display; the model contains no parameter that references the partner. [non-social] |
| Target content | outcome (expected value, win frequency and choice persistence value of each deck). Social context, not social target: cooperation vs competition is manipulated between dyads through instructions, bonus allocation rule and feedback display; the model contains no parameter that references the partner. [non-social] |

## Algorithmic level

**Winning model:** ORL (Outcome Representation Learning; Haines et al., 2018): EV_j(t+1) = EV_j(t) + alpha_rew * (x(t) - EV_j(t)) for gains, alpha_pun for losses; EF_j (win-frequency representation) updated with the same learning rates; PS_j(t+1) = 1/(1+K) for the chosen deck and PS_j(t)/(1+K) for unchosen decks; V_j(t+1) = EV_j(t+1) + EF_j(t+1)*beta_F + PS_j(t+1)*beta_P; softmax over V. 5 parameters: alpha_rew, alpha_pun, K, beta_F (win-frequency weight, called beta_fre), beta_P (perseverance weight, called beta_per). Fit at the dyad level (dyad treated as one agent over the 200-trial sequence).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule value learning with separate gain/loss learning rates plus win-frequency and perseverance components; ORL)

**Class:** prediction error learning (value and outcome-frequency learning with choice perseveration; model-free)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_rew (positive-outcome learning rate; mean fitted value NOT reported), alpha_pun (negative-outcome learning rate; NOT reported), K (perseverance decay; NOT reported), beta_F / beta_fre (win-frequency weight; NOT reported numerically, only group means +/- SEM in Fig. 8; cooperative > competitive, d = 0.543), beta_P / beta_per (perseverance weight; NOT reported). No parameter is marked [S]: none references the partner; all are estimated per dyad treated as a single agent. Table 3 gives the update equations; the paper refers to Haines et al. (2018) and the igt-toolbox for configuration details.

**Update rule (LLM generated):**

```text
Table 3, 'The parameter settings and equations of ORL' (Methods 2.4.2): 'EV_j(t + 1) = EV_j(t) + Arew ⋅ (x(t) − EV_j(t))' [αREW] and 'EV_j(t + 1) = EV_j(t) + Apun ⋅ (x(t) − EV_j(t))' [αPUN], 'capture differential sensitivities to losses and gains'; 'V_j(t + 1) = EV_j(t + 1) + EF_j(t + 1)⋅βF + PS_j(t + 1)⋅βP' [βP > 0, tend to stick to previous choices (persist); βP < 0, tend to switch and select (explore)]; 'PS_j(t + 1) = 1/(1 + K) (choosen); PS_j(t + 1) = PS_j(t)/(1 + K) (unchoosen)' ['a reversal learning component to update the expected outcome frequency of unchosen decks']. Five free parameters: alpha_rew, alpha_pun, K, beta_F, beta_P; the win-frequency representation EF_j is updated with the same learning rates. Fitted at the dyad level.
```

**Social parameter(s):** None. The ORL model has no parameter that represents the partner; the social manipulation (cooperative vs competitive dyads) enters only as a between-group comparison of fitted parameters (beta_fre higher in cooperative dyads, d = 0.543) and as correlations of alpha_rew and beta_per with inter-brain synchrony. The authors acknowledge that the dyad-as-single-agent model sacrifices interpersonal observation and adaptation processes.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| EV (Expected Valence; Busemeyer & Stout) | delta-rule value learning | 3 (per igt-toolbox / Ligneul configuration; not stated in paper) | AIC, BIC, free energy F; Bayesian random-effects group comparison (exceedance probability, estimated model frequency); predictive accuracy fitted 0.431 +/- 0.015, simulated 0.287 +/- 0.008 |
| PVL-delta (Prospect Valence Learning, delta rule) | prospect-utility delta-rule value learning | 4 (per igt-toolbox / Ligneul configuration; not stated in paper) | AIC, BIC, F; exceedance probability; predictive accuracy fitted 0.443 +/- 0.015, simulated 0.274 +/- 0.008 |
| ORL (Outcome Representation Learning) - WINNER | delta-rule value + win-frequency + perseverance learning | 5 (alpha_rew, alpha_pun, K, beta_F, beta_P) | AIC, BIC, F; exceedance probability 0.6-0.8, estimated model frequency > 0.30; predictive accuracy fitted 0.477 +/- 0.014, simulated 0.319 +/- 0.010 |
| VPP (Value-Plus-Perseverance) | prospect-utility delta-rule value learning + perseverance | 8 (per igt-toolbox / Ligneul configuration; not stated in paper) | AIC, BIC, F; exceedance probability; predictive accuracy fitted 0.473 +/- 0.013, simulated 0.304 +/- 0.009; worst on BIC |
| VSE (Value and Sequential Exploration; Ligneul 2019) | delta-rule value learning + sequential exploration bonus | 5 (per igt-toolbox / Ligneul configuration; not stated in paper) | AIC, BIC, F; second-best (delta-AIC = 133.487, delta-BIC = 133.487, delta-F = 107.446 behind ORL); predictive accuracy fitted 0.479 +/- 0.014, simulated 0.339 +/- 0.009 |

**Comparison metric:** BIC, AIC and variational free energy (F) from the VBA toolbox; Bayesian random-effects group model comparison (Stephan et al., 2009) yielding estimated model frequencies and approximate exceedance probabilities on each of the three metrics; predictive accuracy on fitted and simulated data; parameter recovery and model recovery on simulated data

**Fitting method:** individual-level-fit (variational Bayesian inversion per dyad with the igt-toolbox / VBA toolbox; the dyad, not the individual, is the fitted unit)

**Fitted data:** choice behavior (deck choices of the dyad across the 200-trial joint sequence)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** hyperscanning (fNIRS inter-brain synchrony by wavelet transform coherence, FDR-corrected repeated-measures ANOVAs per channel and frequency of interest, permutation tests, Granger causality directionality, Pearson correlations of IBS with ORL parameters and earnings); no fMRI

**Analysis type:** ROI

**Contrasts:**

- IBS: GROUP (competition vs cooperation) x STAGE (decision-making vs feedback) repeated-measures ANOVA on Fisher-z wavelet coherence, per channel, in five data-driven FOIs (0.010-0.013, 0.015-0.017, 0.067-0.071, 0.340-0.381, 0.509-0.605 Hz)
- effects only in FOI2 (0.340-0.381 Hz) and FOI4 (0.015-0.017 Hz)
- COMP > COOP IBS at FPC CH12/CH20/CH21 (BA10), FOI2 (eta-squared-p = 0.138 / 0.146 / 0.139)
- GROUP x STAGE at DLPFC CH6 (BA9) FOI2 (eta-squared-p = 0.176) and CH4 (BA9) FOI4 (eta-squared-p = 0.169): COMP decision-making > feedback
- Granger causality at CH4: STAGE (eta-squared-p = 0.047) and STAGE x DIRECTION (eta-squared-p = 0.036), observer-to-decision-maker coupling during decision > decision-maker-to-observer during feedback
- Correlations: alpha_rew vs CH21 FPC IBS (FOI2) negative (r = -0.28 all dyads
- r = -0.51 competitive)
- earnings vs CH4 DLPFC IBS (FOI4) positive (r = 0.29 all
- r = 0.43 cooperative)
- net score vs CH20/CH21 FPC IBS negative

**Key regions:** Frontopolar cortex (BA10, channels 12/20/21): higher inter-brain synchrony at 0.340-0.381 Hz in competitive than cooperative dyads, negatively related to reward learning rate alpha_rew and to net score. Dorsolateral prefrontal cortex (BA9, channels 4 and 6): group x stage interactions (competitive dyads more synchronized during decision-making than feedback), ultra-low-frequency (0.015-0.017 Hz) CH4 synchrony positively related to cumulative earnings; observer-to-decision-maker directed coupling at CH4 during decision-making. Prefrontal cortex only (fNIRS montage), no posterior coverage.

### Peak coordinates (MNI)

unavailable — not in main text or supplement (fNIRS; the channel-to-MNI optode registration is stated to be in Supplementary Material S2, which was not available locally; the main text gives only Brodmann labels: CH4 and CH6 = BA9 DLPFC, CH12, CH20, CH21 = BA10 FPC)

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fNIRS hyperscanning (22-channel prefrontal montage per person, wavelet transform coherence inter-brain synchrony, Granger causality) + behavioral computational modeling

**Population:** healthy adults (female university-age volunteers, right-handed, no neurological or psychiatric history; Shanghai, China) (not reported as a range; M = 20.40 (SD 1.78) cooperative, M = 20.50 (SD 1.94) competitive)

**Sample size:** N = 128 female participants recruited in 64 dyads; 60 dyads (120 participants) analyzed after exclusions (30 cooperative dyads, 30 competitive dyads); ages M = 20.40 (SD 1.78) cooperative, M = 20.50 (SD 1.94) competitive; all right-handed; a priori power analysis called for 58 dyads

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- the recruitment of an exclusively female sample, while intentional to control for gender-related variability in social cognition, restricts the generalizability of our findings
- our neural measurements were restricted to frontal regions due to equipment-related spatial constraints, whilst social decision-making typically engages a distributed social brain network including the TPJ and STS
- the 1-minute resting-state baseline employed remains relatively brief, and future studies might consider longer baseline recordings or diverse control conditions (e.g., non-interactive tasks) to further isolate task-specific inter-brain coupling
- the computational modeling approach treated each dyad as a single decision-making agent, which inevitably sacrifices granularity in capturing the bidirectional observation and adaptation processes that occur within dyadic interactions, and future social reinforcement learning models could incorporate interpersonal prediction-error signals
- although the IGT is a well-established paradigm for studying risky choices, it abstracts away from the complexities of real-world social risks
- as these frequency ranges were identified through exploratory analyses in a single cohort, their functional interpretation remains preliminary and requires replication in independent samples

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- eligibility_flag (MEDIUM: left empty because a real co-present human partner, turn-taking observation of the partner's choices and outcomes, and a cooperative/competitive incentive manipulation satisfy the social-context criterion, but the learning target is non-social and the model has no social parameter; a reviewer could rule this individual reward learning in a social setting); learning_mode_description source type (MEDIUM: 'self + other, joint' reflects the dyad-level model, in which the partner's outcomes update the same values as own outcomes; from a single participant's perspective the partner's outcomes are observational input); how_model_fit (MEDIUM: the paper names the igt-toolbox and VBA toolbox, which perform variational Bayesian inversion per unit and random-effects group comparison, but does not itself describe the fitting procedure); all_models_tested n_params (LOW for EV, PVL-delta, VPP, VSE: not stated in the paper; numbers given follow the standard configurations in Ligneul's toolbox and Haines et al. 2018 and should be checked); model_params fitted values (cannot be reported: absent from main text); winning_model formula (MEDIUM: Table 3 gives the EV, PS and V equations; the EF (win-frequency) update is not written out in the paper and is described from the cited ORL model); wc_rule8 (MEDIUM: predictive accuracy of choices simulated from fitted parameters is reported as a table of accuracies, not as a posterior predictive reproduction of the behavioral effects); wc_rule10 (HIGH: data and code on request only; the fitting toolbox is public third-party software); coordinates_peak (HIGH that none are in the main text; supplement S2 not accessible); population_age_range (MEDIUM: only means and SDs given, no range); effect_size for beta_fre group difference (HIGH: d = 0.543 as stated)

---

Study ID `0045a962548ae197a_s1` · [Open this study on the review website](../index.html#paper/wang2026a)
