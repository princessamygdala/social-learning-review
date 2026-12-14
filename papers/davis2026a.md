# Davis et al. (2026), Study 1 of 2

**Single neurons in the human substantia nigra encode social learning signals**

Davis, A. N., Perl, O., Kopell, B. H., Heflin, M., Fu, Q. X., Qasim, S. E., Imtiaz, Z., Kato, A., Na, S., Mikail, N., Mayberg, H. S., Montague, P. R., Saez, I., & Gu, X. (2026). Single neurons in the human substantia nigra encode social learning signals. bioRxiv. https://doi.org/10.64898/2026.09.18.752742

2026 · preprint (bioRxiv, posted 2026-09-20, not peer reviewed); the acknowledgments state the data were also used for a PhD dissertation at Mount Sinai (Davis) · [DOI: 10.64898/2026.09.18.752742](https://doi.org/10.64898/2026.09.18.752742)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](davis2026b.md)

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preprint, intracranial · neural, Clinical or lesion, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How the human brain encodes social norm learning signals at the single-neuron level, that is, whether putative dopaminergic neurons in the substantia nigra pars reticulata track trial-by-trial norm prediction errors while participants adapt to the offers of human versus computer partners in an iterated ultimatum game.

**Study focus (LLM generated):** norm learning / norm adaptation: updating an internal fairness norm from a sequence of ultimatum-game offers, and the encoding of norm prediction error valence by putative dopaminergic single neurons in the human substantia nigra pars reticulata (human vs computer partners)

**Task description:** Parkinson's disease patients undergoing awake DBS surgery played an iterated ultimatum game as responder while a microelectrode recorded single units in the SNr: on each of 30 trials a new fictional human avatar (or, in a second block, a computer) proposed a split of \$20 giving the participant \$1-\$9, and the participant accepted (both parties receive the split) or rejected (both receive nothing). Money was hypothetical; in the two-block version participants also rated their mood after a random third of trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (sequence of fictional human-avatar proposers; computer proposer in the control block); the offer amount (proposed split) on each trial |
| Target (learns about) | group / social structure: the fairness norm, i.e., what proposers typically offer (internal norm f and the norm prediction error), which sets the subjective utility of accepting |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | ε (norm adaptation rate), β (softmax temperature), f0 (initial norm); α (disadvantageous-inequity sensitivity) fixed to the group mean |
| θ, social parameter | epsilon, f_0 |
| Y, fit to | choice behavior (binary accept/reject per trial); model-derived nPEs then regressed on single-unit firing rates and on self-reported mood ratings |

## Computational level

**Players:** Single agent (participant as responder), sequential dyadic (a new fictional human-avatar proposer each trial; one block with a 'computer' proposer in 12 of 27 sessions); no real interacting partner

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Norms, conformity and collective influence; Social exchange; Norm learning; Fairness and inequity

**Agent goal:**

- Prediction: Predicting the size of the next offer, held as the running internal norm f whose deviation from the received offer is the norm prediction error.
- Evaluation: Evaluating the subjective utility of each offer as the offer minus alpha-weighted disadvantageous inequity relative to the internal norm (Fehr-Schmidt utility).
- Action / policy: Choosing to accept or reject each offer via a softmax on the subjective utility.
- Rule acquisition: Acquiring and updating the fairness norm (what proposers typically offer) from the sequence of offers via a Rescorla-Wagner norm adaptation rate, with a separately estimated initial norm.

**Partner type:** artificial (Scripted offers (pseudorandomized, \$1-\$9) presented by fictional 'human' avatars (a new avatar each trial) or, in the full version, by a 'computer' partner block; no real interacting partner and no real money (participants imagined splitting \$20).)

**Setting:** lab

**Stimuli:** human avatar images with names (varying gender and physical features) or a computer icon; numeric proposed splits of \$20; split-result screen; accept/reject buttons; mood-rating face scale (0-100)

### Main results and effect sizes

- Acceptance rose with offer size (mixed logistic beta = -0.85 +/- 0.071 on rejection coding; OR = 0.43, 95% CI [0.37, 0.49]); no effect of partner condition (beta = -0.93 +/- 0.65; OR = 0.40, 95% CI [0.11, 1.41]) or offer x condition (beta = 0.14 +/- 0.12; OR = 1.15); overall rejection rate did not differ between human and computer blocks (beta = -0.14 +/- 0.18; OR = 0.87, 95% CI [0.61, 1.25]).
- Mood was higher after accepted than rejected offers (beta = 0.50 +/- 0.22; OR = 1.64, 95% CI [1.07, 2.53]).
- Model comparison (10 models): the static FS: fixed alpha model had the lowest total BIC (expected frequency 0.435; protected exceedance probability 0.932), the RW: fixed alpha model was second (delta BIC = 13.707; expected frequency 0.174; PXP 0.043; mean BIC 10.45 vs 10.93); Q-learning fit worse than all nine norm models. RW: fixed alpha was selected as the interpretive model because of better model recovery (45.47% vs 37.62%).
- Parameter recovery for RW: fixed alpha: temperature r = 0.51, norm adaptation rate r = 0.86, initial norm r = 0.94. Posterior predictive checks reproduced rejection rates (human observed 0.662 vs simulated 0.652; computer 0.542 vs 0.500) and individual rejection rates (r = 0.914, 95% CI [0.823, 0.959]).
- Internal norms were higher when playing human than computer avatars (regression on trial-wise norm: condition beta = 2.5 +/- 0.64; initial norm f0 mixed model: beta = -4.76 +/- 2.00, OR = 0.0085); temperature (beta = 0.80 +/- 0.83) and adaptation rate (beta = 0.053 +/- 0.030) did not differ.
- Model-derived nPEs predicted subsequent mood (r = 0.31, 95% CI [0.13, 0.47]; mixed beta = 0.31 +/- 0.09, OR = 1.36), also after controlling for choice (beta = 0.24 +/- 0.11, OR = 1.27).
- SNr putative dopaminergic units (n = 31 human, 16 computer) fired more in the 1000 ms after offer reveal on positive- than negative-nPE trials in the human condition (nPE valence beta = 0.19 +/- 0.073, 95% CI [0.05, 0.34]) but not the computer condition (beta = -0.02 +/- 0.077); pooled model: valence beta = 0.20 +/- 0.073 and valence x condition beta = -0.22 +/- 0.11, 95% CI [-0.43, -0.01]; nPE magnitude was not encoded; valence survived controlling for offer size (beta = 0.12 +/- 0.051; offer beta = -0.0036 +/- 0.0047).
- SNr putative DA firing before mood ratings did not track mood (r = -0.09, 95% CI [-0.21, 0.03]; beta = -0.027 +/- 0.019).

**Effect sizes:**

- Mixed-model betas +/- SEM with odds ratios and 95% CIs as listed in main_result (behavior: OR 0.43 offer size; OR 1.64 choice on mood; neural: nPE valence beta = 0.19 (human), 0.20 (pooled), valence x condition beta = -0.22); Pearson r = 0.31 (nPE-mood), r = 0.914 (posterior predictive individual fit), r = 0.51/0.86/0.94 (parameter recovery), r = -0.09 (firing-mood); model evidence: PXP 0.932 (FS: fixed alpha) vs 0.043 (RW: fixed alpha), delta BIC 13.707. No standardized effect sizes (d, eta-squared) reported.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a new fictional human-avatar proposer on every trial; in the control block a 'computer' proposer, non-social) [social] |
| Source content | outcome (the proposed split, i.e., the offer amount to the participant) [social] |
| Target type | group / social structure (the population of proposers: what partners typically offer, i.e., the fairness norm) [social] |
| Target content | state (expected offer / internal fairness norm f_i, and the norm prediction error s_i - f_i-1 that drives accept/reject utility) [social] |

## Algorithmic level

**Winning model:** RW: fixed alpha (norm adaptation model). Utility U_i(s_i) = s_i - alpha * max{f_i - s_i, 0}; norm update f_i = f_i-1 + epsilon * (s_i - f_i-1), where nPE = s_i - f_i-1; p(accept) = e^(beta U_i) / (1 + e^(beta U_i)). Free parameters: beta (temperature), f0 (initial norm), epsilon (norm adaptation rate); alpha (unfairness sensitivity) fixed to the group mean alpha. Fitted means +/- SEM (Table 1): human blocks beta 4.31 +/- 1.43, f0 14.96 +/- 0.86, epsilon 0.02 +/- 0.01; computer blocks beta 5.19 +/- 3.19, f0 10.20 +/- 2.54, epsilon 0.08 +/- 0.04. Caveat: the model with the lowest total BIC and a protected exceedance probability of 0.932 was the static FS: fixed alpha model (no norm updating); the authors selected RW: fixed alpha because it had better model recovery (45.47% vs 37.62%) and passed parameter recovery and posterior predictive checks.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule update of an internal fairness norm) combined with a Fehr-Schmidt inequity-aversion utility function and softmax choice; compared against Bayesian observer (conjugate normal) norm updating, static Fehr-Schmidt utility, and Q-learning

**Class:** norm prediction error learning (updating an expectation about others' offers) feeding utility-based accept/reject choice

**MB / MF / Bayesian:** MF (delta-rule update of a norm expectation; the authors describe the nPE as 'model-based' relative to a classic RPE, but the update rule is a Rescorla-Wagner delta rule); the comparison set also included Bayesian and static-utility models

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- RW: fixed alpha model: beta = softmax temperature (stated range [0,1] in Methods, but fitted means 4.31 +/- 1.43 human, 5.19 +/- 3.19 computer); f0 = initial internal norm [S] (free; 14.96 +/- 0.86 human, 10.20 +/- 2.54 computer; higher for human avatars, mixed model condition beta = -4.76 +/- 2.00, OR = 0.0085); epsilon = norm adaptation rate [S] (0.02 +/- 0.01 human, 0.08 +/- 0.04 computer; n.s. by condition, beta = 0.053 +/- 0.030); alpha = sensitivity to disadvantageous inequity / envy [S] (fixed to the group mean of alpha estimated when free; the numeric group value is not given in the main text, only in S2 Table which is not available). Q-learning control: eta = 0.8 fixed discount; alpha = learning rate; beta. Bayesian models: prior hyperparameters (mu0, k0, nu0, sigma0) not specified numerically.

**Update rule (LLM generated):**

```text
Utility: Ui(si) = si − α ∙ max{fi − si, 0} (Materials and Methods, 'Computational modeling', Fehr-Schmidt inequality-aversion utility, unnumbered display after line 610). Choice: pi(si) = e^{βUi(si)} / (1 + e^{βUi(si)}) (same section, softmax). Norm update (the learning rule): fi = fi−1 + ε(si − fi−1) (same section, 'In the RW models, the norm is updated as follows'). "Here, the internal norm (fi) at trial i equals the norm at the previous trial (fi-1) plus the product of norm adaptation rate (ε ∈ [0,1]) and the difference between an offer (si) and the internal norm at the previous trial (fi-1), or the nPE." In the selected RW: fixed α model, β, f0 and ε are free and α is fixed to the group mean of α estimated when free.
```

**Social term (LLM generated):**

```text
The learned quantity is the internal fairness norm f, i.e. the expected offer from a social partner, and the prediction error is the norm prediction error nPE = si − fi−1 in fi = fi−1 + ε(si − fi−1). The social preference term is α in Ui(si) = si − α ∙ max{fi − si, 0}, "the participant's unwillingness to accept an offer below the internal norm at that trial. Higher values of α represent greater aversion to unfairness." Partner identity acts on the initial norm f0: fitted means (Table 1) f0 = 14.96 ± 0.86 for human-avatar blocks vs 10.20 ± 2.54 for computer-avatar blocks (mixed model condition effect β = −4.76 ± 2.00, OR = 0.0085); ε = 0.02 ± 0.01 vs 0.08 ± 0.04 (n.s.); β = 4.31 ± 1.43 vs 5.19 ± 3.19. The single-neuron regressor is the valence and magnitude of the model-derived nPE.
```

**Social parameter(s):** f0 (initial internal fairness norm: the expected offer from a partner; higher for human than computer avatars); epsilon (norm adaptation rate: how much each partner's offer, via the norm prediction error s_i - f_i-1, updates the norm); alpha (envy / sensitivity to disadvantageous inequity, fixed at the group mean in the selected model). The neural regressor is the sign (valence) and magnitude of the model-derived nPE.

**Social parameter, fitted value:** epsilon, f_0

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RW: fixed f0 | Rescorla-Wagner (delta-rule norm update f_i = f_i-1 + epsilon(s_i - f_i-1)) with Fehr-Schmidt utility and softmax; initial norm fixed at \$10 | 3 (alpha, epsilon, beta) | total BIC (not winning); model recovery 9.72% |
| RW: variable f0 | Rescorla-Wagner norm update with Fehr-Schmidt utility and softmax; initial norm free | 4 (alpha, epsilon, beta, f0) | total BIC (not winning); model recovery 1.28% |
| RW: fixed alpha (selected model) | Rescorla-Wagner norm update with Fehr-Schmidt utility and softmax; initial norm free, alpha fixed to the group mean | 3 free (epsilon, beta, f0); alpha fixed | second-lowest total BIC (delta BIC = 13.707 vs FS: fixed alpha; mean BIC 10.93; expected frequency 0.174; protected exceedance probability 0.043); model recovery 45.47%; chosen for identifiability, parameter recovery and posterior predictive checks |
| Bayes: fixed f0 | Bayesian observer (normal-inverse-chi-squared conjugate updating of the mean offer; norm = posterior mean mu_i) with Fehr-Schmidt utility and softmax; initial norm fixed at \$10 | not stated (alpha and beta free; prior hyperparameters k0, nu0 not specified) | total BIC (not winning); model recovery 9.33% |
| Bayes: variable f0 | Bayesian observer norm update with Fehr-Schmidt utility and softmax; initial norm free | not stated (alpha, beta, f0 free) | total BIC (not winning); model recovery 0.41% |
| Bayes: fixed alpha | Bayesian observer norm update with Fehr-Schmidt utility and softmax; initial norm free, alpha fixed to the group mean | not stated (beta, f0 free; alpha fixed) | total BIC (not winning); model recovery 45.88% |
| FS: fixed f0 | Fehr-Schmidt inequity-aversion utility with a static (non-updating) norm fixed at \$10 and softmax | 2 (alpha, beta) | total BIC (not winning); model recovery 45.83% |
| FS: variable f0 | Fehr-Schmidt utility with a static free norm and softmax | 3 (alpha, beta, f0) | total BIC (not winning); model recovery 0.71% |
| FS: fixed alpha | Fehr-Schmidt utility with a static free norm, alpha fixed to the group mean, softmax | 2 free (beta, f0); alpha fixed | LOWEST total BIC (mean BIC 10.45; expected model frequency 0.435; protected exceedance probability 0.932; Bayesian omnibus risk 0.023) but weaker model recovery (37.62%); not selected as the interpretive model |
| Q-learning (classic RPE control) | Q-learning over accept/reject action values with temporal discounting eta = 0.8 (fixed), Fehr-Schmidt utility as the reward for accepting, softmax on Q(accept) - Q(reject) | not stated (learning rate alpha and beta free; eta fixed; whether the utility alpha and norm are also free is not stated) | total BIC worse than all 9 norm models (across, within human, within computer blocks); model recovery 50.79% |

**Comparison metric:** Total BIC summed across sessions (group level) and individual minimum BIC; delta BIC, expected model frequency and protected exceedance probability (Bayesian omnibus risk = 0.023, participant level) for the two best models; 10 x 10 model recovery matrix and 4 x 4 class-level recovery matrix (29 synthetic sessions x 200 repetitions); parameter recovery by Pearson correlation; posterior predictive checks of rejection rates

**Fitting method:** individual-level-fit: each model fitted to each behavioral session, with human and computer blocks fitted separately (29 datasets: 21 human, 8 computer); fixed-alpha models used a two-step procedure (alpha first estimated as a free parameter, then fixed at the group mean). Fitting algorithm (MLE vs other) not explicitly named; BIC-based comparison implies likelihood fitting.

**Fitted data:** choice behavior (binary accept/reject per trial); model-derived nPEs then regressed on single-unit firing rates and on self-reported mood ratings

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (no fMRI); intracranial single-unit electrophysiology analyzed with model-based mixed-effects regression: z-scored firing rate of putative DA units in the 1000 ms after offer reveal regressed on model-derived nPE valence, nPE magnitude, their interaction and partner condition, random effect for unit

**Analysis type:** ROI

**Contrasts:**

- Positive vs negative nPE trials (1000 ms after split reveal), human condition: nPE valence beta = 0.19 +/- 0.073 (95% CI [0.05, 0.34])
- nPE magnitude beta = -0.0015 (n.s.)
- magnitude x valence beta = -0.074 (n.s.)
- Same model, computer condition: valence beta = -0.02 +/- 0.077 (n.s.)
- Pooled: valence beta = 0.20 +/- 0.073
- valence x condition (human > computer) beta = -0.22 +/- 0.11
- Valence controlling for offer size: beta = 0.12 +/- 0.051 (continuous offer) and 0.11 +/- 0.051 (categorical offer)
- offer size n.s.
- Firing 1000 ms before mood rating vs mood: beta = -0.027 +/- 0.019 (n.s.)

**Key regions:** Substantia nigra pars reticulata putative dopaminergic single units (40 of 69 sorted units; firing rate <= 15 Hz, biphasic waveform > 0.8 ms) encode norm prediction error valence after offer reveal, more strongly with human than computer partners; no encoding of nPE magnitude or of mood. Globus pallidus internus units (separate control cohort) showed no significant nPE effect.

### Peak coordinates (MNI)

unavailable — not in main text or supplement

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** other: intracranial single-unit electrophysiology (intraoperative tungsten microelectrode recording in the SNr during DBS lead implantation, Alpha Omega system, OSORT spike sorting) + behavioral (computational modeling of choices)

**Population:** clinical: Parkinson's disease patients undergoing DBS surgery (STN target), off dopaminergic medication, intraoperative (older adults; mean 65 years +/- 1.93 (SEM) for the SNr cohort; range not reported)

**Sample size:** SNr cohort: N = 19 Parkinson's disease patients (16 men, 3 women; age 65 +/- 1.93 years, mean +/- SEM), 27 recording sessions (15 human-only sessions in 10 patients; 12 human + computer sessions in 9 patients; some patients recorded in both hemisphere surgeries). After exclusion of flat sessions (3 human, 3 computer blocks): 29 behavioral datasets (21 human blocks, 8 computer blocks). Mood analyses: 6-7 human and 5-6 computer blocks. Units: 69 clusters, 40 putative DA units; 31 analyzed in the human condition, 16 in the computer condition, 12 in the mood analysis. Whole paper: 24 patients (21 men, 3 women; 62 +/- 2.4 years).

**Publication type:** preprint (bioRxiv, posted 2026-09-20, not peer reviewed); the acknowledgments state the data were also used for a PhD dissertation at Mount Sinai (Davis)

**Preregistered:** Not reported (no preregistration statement; data and code deposited at figshare, https://doi.org/10.6084/m9.figshare.29082671.v2)

**Code / repository:** not reported

**Limitations (from the paper):**

- The study participants are largely male and of advanced age, which is characteristic of those who are most likely to undergo DBS surgery for PD
- our study therefore may not account for sex- or age-related differences in social norm processing
- these participants also all have PD, which is characterized by behavioral rigidity, mental inflexibility, and reduced ability to switch cognitive strategies
- PD pathology additionally impacts our targeted brain regions, causing hyperactivity in SNr and GPi neurons due to reduced dopaminergic input
- the dopaminergic signaling in these patients occurs within an inherently dopamine depleted state, which means that the results of this study may not be generalizable to the dopaminergic circuitry of healthy individuals
- single-unit neural data is not as readily available for comparison, given the highly invasive nature of these recordings
- this study is limited in its sample size of participants
- this study incorporates data collected from those who played both the human and computer conditions as well as from those who played only the human condition, which creates imbalance in condition exposure
- this study is also limited in its ability to define precisely how recorded single neuron activity in the SN translates into dopamine levels in the striatum
- this study does not demonstrate a causal role for these neurons in social norm processing
- lack of a statistically significant effect in the GPi population could be related to the limited sample size of recorded units in this region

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

- winning_model (MEDIUM: the paper's interpretive model is the second-best by BIC; recorded as the authors' selected model with the BIC winner stated); model_params beta (LOW: stated bound [0,1] contradicts fitted means > 4; fixed alpha value not in text); all_models_tested n_params for Bayesian and Q-learning models (LOW: not stated); how_model_fit (MEDIUM: fitting algorithm not named; MLE inferred from BIC); model_mb_mf (MEDIUM: delta-rule norm update coded MF although the authors contrast nPE with a 'classic RPE' and call it model-based); analysis_type (MEDIUM: single recording site coded as ROI); coordinates_peak (HIGH that no MNI coordinates exist: only patient-specific Leksell coordinates in S6 Table, which was not available); population_age_range (MEDIUM: only mean +/- SEM given); learning_about target type (MEDIUM: fairness norm coded as group/social structure; could be coded as 'other' if the norm is read as an expectation about the next single proposer); wc_rule3 (MEDIUM: simulations were run for model recovery and posterior prediction, not described as a pre-fitting step)

---

Study ID `d8289799a3c4f2e7a_s1` · [Open this study on the review website](../index.html#paper/davis2026a)
