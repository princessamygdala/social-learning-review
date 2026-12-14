# Thompson & Westwater (2017)

**Alpha EEG power reflects the suppression of Pavlovian bias during social reinforcement learning**

Thompson, J. C., & Westwater, M. L. (2017). Alpha EEG power reflects the suppression of Pavlovian bias during social reinforcement learning. *bioRxiv*, 153668. https://doi.org/10.1101/153668

2017 · preprint (biorxiv; not certified by peer review) · [DOI: 10.1101/153668](https://doi.org/10.1101/153668)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: preprint, EEG · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People were pulled toward approaching for smiles and withholding for anger even when this conflicted with what the task rewarded, showing that social feedback carries the same Pavlovian pull as monetary feedback. The individual strength of that pull was uncorrelated across the two feedback types and was accompanied by different oscillatory signatures, which suggests the control of social and nonsocial Pavlovian bias is not a single capacity.

**Research question (LLM generated):** Whether learning from facial expressions is distorted by automatic action tendencies in the same way as learning from money, and what oscillatory activity accompanies the control of that distortion.

**Study focus (LLM generated):** Social reinforcement learning; Pavlovian-Instrumental interactions during learning from social (facial expression) feedback

**Task description:** Participants performed a Go/No-Go learning task where four abstract cue shapes signaled whether to respond (Go) or withhold response (No-Go), with social feedback (happy/angry faces) or monetary feedback (+/- 25 cents) provided probabilistically (80/20). The design orthogonalized action (Go/No-Go) and outcome valence (Win/Avoid Loss), creating congruent (Go-to-Win, NoGo-to-Avoid) and incongruent (Go-to-Avoid, NoGo-to-Win) Pavlovian-Instrumental conditions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (strangers' facial expressions — happy/angry faces as social reward/punishment feedback) |
| Target (learns about) | World (cue-action contingencies — which Go/No-Go response is correct for each cue shape) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β, b, π, ρ |
| θ, social parameter | - π |
| Y, fit to | Choice behavior (trial-by-trial Go/No-Go responses) + EEG power (trial-by-trial alpha/theta band power as regressor in model) |

## Computational level

**Players:** Single agent (participant), no interactive partner (faces are non-contingent feedback stimuli)

**Agent constellation:** Individual (Happy/angry faces are non-contingent probabilistic feedback stimuli in a Go/No-Go task; no live social partner is present.)

**Topic (LLM generated):** Advice, instruction and communicated information; Evaluative feedback from an agent [medium confidence]

**Agent goal:**

- Prediction: Learning which cue shapes predict a social reward (smile) or a social punishment (scowl) irrespective of the action taken, i.e. the Pavlovian value of each of the four cues.
- Evaluation: Updating the instrumental value of Go versus No-Go for each cue from probabilistic (80/20) happy/angry face or +/- 25c feedback.
- Action / policy: Selecting Go or No-Go on each cue, including on the two incongruent conditions (Go to Avoid Loss, No-Go to Win) where the correct action requires overriding the Pavlovian approach/withdrawal bias.

**Partner type:** none (No social counterpart: reward and punishment were smiling and angry NimStim photographs of 18 male and 18 female identities, chosen at random per trial and delivered probabilistically by the task.)

**Setting:** lab

**Stimuli:** Abstract cue shapes (4 per task version), NimStim happy/angry facial expressions (18 male, 18 female), monetary symbols (+\$/-\$/=)

### Main results and effect sizes

- Pavlovian bias present in both Social and Monetary tasks: accuracy higher in no-conflict than conflict conditions for Social (posterior mean slope = 10.72 [95% HDI: 4.17, 17.52]) and Monetary (posterior mean slope = 11.33 [0.11, 21.93])
- RTs faster for Go-to-Win than Go-to-Avoid for Social (posterior mean diff = -0.08 [-0.14, -0.01]) and Monetary (posterior mean diff = -0.16 [-0.31, -0.02])
- Pavlovian bias indices (PPB) above 50% for both tasks: Social PPB 95% HDI [56.68, 68.15]; Monetary PPB [56.59, 76.02]
- Social and Monetary PPB not correlated across participants (posterior mean r = 0.13 [-0.79, 0.88])
- Conflict-specific alpha power negatively correlated with PPB in Social task (frontal/posterior cluster: 20-268ms; p = 0.005 corrected)
- Conflict-specific theta power negatively correlated with PPB in Monetary task (frontal/parietal cluster: 200-528ms; p = 0.002 corrected)
- Model-based Pavlovian parameter (π) correlated with PPB: Social (posterior mean r = 0.77 [0.40, 0.98]); Monetary (posterior mean r = 0.74 [0.45, 0.96])
- Winning computational model (M4a): alpha EEG modulates Pavlovian influence trial-by-trial for Social task; theta EEG modulates Pavlovian influence for Monetary task

**Effect sizes:**

- Posterior mean slopes, HDIs, and correlations reported above (Bayesian framework; no frequentist effect sizes like Cohen's d reported)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (faces of strangers) [social] |
| Source content | outcome (happy/angry facial expressions as reward/punishment) [social] |
| Target type | world (cue-action contingencies) [non-social] |
| Target content | action/policy (correct Go/No-Go response to cue shapes) [non-social] |

## Algorithmic level

**Winning model:** - Social task: M4a: Q + Go + Pavlovian * EEG(alpha), where Q(Go|s) = Q(Go|s) + b + (ρ * EEG_alpha + π) * V(S); 5 params: α, β, b, π, ρ - Monetary task: M4a: Q + Go + Pavlovian * EEG(theta), where Q(Go|s) = Q(Go|s) + b + (ρ * EEG_theta + π) * V(S); 5 params: α, β, b, π, ρ

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (dual-system: Instrumental + Pavlovian)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α: learning rate [0,1]
- β: inverse temperature (softmax)
- b: Go bias
- π: Pavlovian bias strength [S]
- ρ: EEG modulation of Pavlovian influence [S] (trial-by-trial weight of alpha/theta EEG on Pavlovian system)  (Note: Mean fitted parameter values are shown in Figure 4A as posterior distributions but exact numerical group means are not reported in text.)

**Update rule (LLM generated):**

```text
Methods 'Computational modeling' (pp. 12-13, bioRxiv 153668): M1: Q_t(a_t|s_t) = Q_{t−1}(a_t|s_t) + α(r_t − Q_{t−1}(a_t|s_t)); Pavlovian value: V_t(S_t) = V_{t−1}(S_t) + α(r_t − V_{t−1}(S_t)); winning M4a: Q_t(Go|s_t) = Q_t(Go|s_t) + b + (ρ ∗ EEG + π) ∗ V_t(S_t) (Q+Go+Pavlovian∗EEG model); choice: p(a_t|s_t) = exp(Q_t(a_t|s_t) ∗ β) / Σ exp(Q_t(a|s_t) ∗ β)
```

**Social parameter(s):** - π (Pavlovian bias): strength of Pavlovian influence on Go action values; V(S) represents learned stimulus value from social reward/punishment history - ρ (EEG modulation): weight of trial-by-trial EEG power on Pavlovian influence during conflict trials

**Social parameter, fitted value:** - π

### Model comparison

- 1. M1: Q-learning
- family: Q-learning
- n_params: 2 (α, β)
- metric: WAIC (Social: 4092, Monetary: 3525)
- 2. M2: Q + Go
- family: Q-learning + Go bias
- n_params: 3 (α, β, b)
- metric: WAIC (Social: 3661, Monetary: 3014)
- 3. M3: Q + Go + Pavlovian
- family: Q-learning + Go + Pavlovian
- n_params: 4 (α, β, b, π)
- metric: WAIC (Social: 3373, Monetary: 2747)
- 4. M4a: Q + Go + Pav * EEG (alpha)
- n_params: 5 (α, β, b, π, ρ)
- metric: WAIC (Social: 3358, Monetary: 2714)
- 5. M4a: Q + Go + Pav * EEG (theta)
- n_params: 5 (α, β, b, π, ρ)
- metric: WAIC (Social: 3371, Monetary: 2697)
- 6. M4b: Q * EEG + Go + Pav (alpha)
- n_params: 5
- metric: WAIC (Social: 3364)
- 7. M4c: Q/Pav * EEG + Go (alpha)
- n_params: 5
- metric: WAIC (Social: 3366)
- 8. M4b: Q * EEG + Go + Pav (theta)
- n_params: 5
- metric: WAIC (Monetary: 2938)
- 9. M4c: Q/Pav * EEG + Go (theta)
- n_params: 5
- metric: WAIC (Monetary: 2747)

**Comparison metric:** WAIC (Widely-Applicable Information Criterion; Watanabe, 2013)

**Fitting method:** Individual-level fit via hierarchical Bayesian estimation (HMC/NUTS in Stan; group-level priors, individual-level random effects)

**Fitted data:** Choice behavior (trial-by-trial Go/No-Go responses) + EEG power (trial-by-trial alpha/theta band power as regressor in model)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none (EEG study, not fMRI)

**Analysis type:** N/A (EEG scalp-level analysis with cluster-based permutation testing; no structural/functional MRI)

**Contrasts:**

- Conflict (Go-to-Avoid + NoGo-to-Win) vs. No Conflict (Go-to-Win + NoGo-to-Avoid) in theta, alpha, beta bands
- Correlation of conflict-specific EEG power with PPB and model π parameter

**Key regions:** parietal

### Peak coordinates (MNI)

unavailable — EEG study; no MNI/source-localized coordinates reported

## Study methodology, limitations and future directions

**Study design:** experiment (social (facial) vs monetary feedback and Pavlovian-Instrumental conflict in Go/NoGo learning)

**Field of study:** Neuroscience

**Method:** EEG (122-channel high-density)

**Population:** healthy adults

**Sample size:** N = 20 (22 recruited, 2 excluded for psychological treatment; 15 female; M_age = 18.6, SD = 1.3; 13 White/Latino, 5 Asian, 2 African-American, 2 Biracial/Other)

**Publication type:** preprint (biorxiv; not certified by peer review)

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The winning trial-by-trial model had EEG power modulate the Pavlovian bias pi: frontal alpha power suppressed pi during social learning while frontal theta power suppressed pi during monetary learning; the Pavlovian parameter correlated with behavioral Pavlovian performance bias.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge: the computational approach represents both Pavlovian and Instrumental systems as model-free, which is "likely an oversimplification, as model-based strategies play an important role in controlling behavior including learning from social feedback"
- the study uses facial expressions only as social feedback, which is only one form of social signal
- the EEG scalp-level analysis cannot definitively identify the neural sources of alpha vs. theta effects

**Future directions (from the paper):**

- The computational approach represents both Pavlovian and Instrumental systems as model-free, which is likely an oversimplification, as model-based strategies play an important role including learning from social feedback.
- Two explanations for the frequency-dependent (alpha vs theta) effects seem likely (two distinct networks versus a largely overlapping network with distinct subregions), leaving open which account holds.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: partly |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_params fitted values: MEDIUM — posterior distributions shown in Figure 4A but exact group means not stated in text
- wc_10 (transparency): MEDIUM — no mention of open data/code
- No supplement available — confirmed no supplement file exists

## Task figure

![Task figure](../task_figures/a4d0cf163e6e71f5b.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a4d0cf163e6e71f5b_s1` · [Open this study on the review website](../index.html#paper/thompson2017a)
