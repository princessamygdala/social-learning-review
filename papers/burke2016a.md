# Burke et al. (2016)

**Partial adaptation of obtained and observed value signals preserves information about gains and losses**

Burke, C. J., Baddeley, M., Tobler, P. N., & Schultz, W. (2016). Partial adaptation of obtained and observed value signals preserves information about gains and losses. *The Journal of Neuroscience*, *36*(39), 10016-10025. https://doi.org/10.1523/JNEUROSCI.0487-16.2016

2016 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.0487-16.2016](https://doi.org/10.1523/JNEUROSCI.0487-16.2016) · [code/repository](http://mbb-team.github.io/VBA-)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: code available, fMRI · neural, Healthy adults, Psychology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Both experienced and observed outcome values were rescaled to their context but only partly, preserving information about whether the context was one of gains or losses. The adaptation appeared in striatal and ventromedial prefrontal regions for one's own outcomes and in temporoparietal and inferior frontal regions for observed ones, so observational value coding obeys the same normalization principle in a partly separate substrate.

**Research question (LLM generated):** Whether the values of one's own and of an observed other's outcomes are rescaled to the current gain or loss context.

**Study focus (LLM generated):** Observational learning; adaptive coding of obtained and observed outcome values across gain and loss contexts.

**Task description:** Participants performed a social 2-armed bandit task alternating between gain blocks (+10/0 points) and loss blocks (0/-10 points), choosing between two abstract fractal stimuli to maximize points. On each trial, participants first observed a confederate make a choice and receive an outcome on the same stimuli before making their own choice.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own reward outcomes) and other (confederate's observed outcomes); reward/punishment feedback in gain/loss contexts |
| Target (learns about) | World; stimulus-outcome contingencies (which fractal is better in each block) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (option-value learning rate), α₂ (context-value learning rate), β (softmax inverse temperature) |
| θ, social parameter | alpha_2 |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (gender-matched confederate; computer-controlled but presented as real)

**Agent constellation:** Dyadic-observation (Participant observes a single confederate's choice and outcome each trial before making their own choice; participants were explicitly told the confederate could not observe them, so the exchange is one-directional with no live response back from the confederate.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Observational learning [medium confidence]

**Agent goal:**

- Prediction: Predicting which of the two fractals is the better option (p = 0.8 of the good outcome) in the current gain or loss block, from own and observed outcomes.
- Evaluation: Valuing each outcome (+10, 0, -10) relative to the range available in the current block, i.e. how far activity rescales to block context for obtained versus observed outcomes.
- Action / policy: Choosing the left or right fractal on each of the participant's own turns to maximize points in gain blocks and minimize losses in loss blocks.

**Partner type:** artificial (A gender-matched confederate was physically present and introduced as a second player, but never performed the task: all displayed choices and outcomes were computer-controlled and identical across participants.)

**Setting:** lab

**Stimuli:** Abstract fractal stimuli, numerical point outcomes (+10, 0, -10), confederate photograph

**Keywords:** adaptive coding, context, reference dependence, reward

### Main results and effect sizes

- Main Results:
- Relative (context-dependent) learning model outperformed absolute value learning model (BIC comparison: T = 3.05, p < 0.01; exceedance probability XP = 1.0)
- Partial adaptive coding of obtained outcomes in putamen (peak 24, 8, 14; classification accuracy 85%) and vmPFC (peak 4, 34, -22; accuracy 75%)
- Partial adaptive coding of observed outcomes in left TPJ/pSTS (peak -54, -44, 6; accuracy 85%) and left IFG (peak -44, 20, 14; accuracy 84%)
- No evidence for full adaptive coding or absolute value coding in multivariate patterns
- Univariate analysis confirmed partial adaptive coding in ventral striatum for obtained outcomes and IFG/STS for observed outcomes
- Univariate absolute value coding in posterior vmPFC (obtained) and ventral IFG/TPJ (observed)
- Significant main effect of model in vmPFC (F = 75.97, p < 0.001) and putamen (F = 72.41, p < 0.001): partial adaptation classifier outperformed full and absolute models

**Effect sizes:**

- Partial adaptation vs full/absolute in vmPFC: F = 75.97, p < 0.001; Tukey HSD p < 0.001
- Partial adaptation vs full/absolute in putamen: F = 72.41, p < 0.001; Tukey HSD p < 0.001
- Partial adaptation vs full/absolute in TPJ: F = 66.4, p < 0.001; Tukey HSD p < 0.001
- Partial adaptation vs full/absolute in IFG: F = 57.3, p < 0.001; Tukey HSD p < 0.001
- Behavioral model comparison: T = 3.05 (relative > absolute model BIC)
- Note: No Cohen's d, r, eta-squared, or beta values reported; only F and t statistics with p-values

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (reward/punishment feedback; +10, 0, -10 points) [non-social] |
| Target type | world [non-social] |
| Target content | stimulus (stimulus-outcome contingencies of abstract fractals) [non-social] |

## Algorithmic level

**Winning model:** Relative Q-learning with context-dependent prediction errors (alpha, alpha_2 [contextual LR], beta)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate for option values Q): fitted values not reported
- alpha_2 (learning rate for block context value V) [S - context-dependent]: fitted values not reported
- beta (softmax inverse temperature): fitted values not reported  Model equations:
- Absolute model: Q_{t+1}(b, c) = Q_t(b, c) + alpha * delta_C, t; where delta_C, t = R_C, t - Q(b, c)
- Relative model: delta_C, t = R_C, t - V(b) - Q(b, c); V_{t+1}(b) = V_t(b) + alpha_2 * delta_V; where delta_V = R_t - V_t
- Decision: P(b, x) = (1 + exp(beta * (Q(b, y) - Q(b, x))))^{-1}

**Update rule (LLM generated):**

```text
Q_{t+1}(b, c) = Q_t(b, c) + αδ_{C, t}; relative model: δ_{C, t} = R_{C, t} − V_t(b) − Q(b, c); V_{t+1}(b) = V_t(b) + α2 δ_V; δ_V = R_t − V_t; P_t(b, x) = (1 + exp(β(Q_t(b, y) − Q_t(b, x))))^{−1} (Materials and Methods 'Behavioral analysis', p. 10018)
```

**Social parameter(s):** alpha_2 (contextual learning rate) - governs how quickly the reference point (block context value V) is updated, enabling context-dependent evaluation that applies to both self and observed outcomes. Note: this parameter is not exclusively social but enables the adaptive coding that extends to social observation.

**Social parameter, fitted value:** alpha_2

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Absolute value Q-learning | Q-learning | 2 | BIC |
| Relative value Q-learning (contextual) | Q-learning with contextual adaptation | 3 | BIC |

**Comparison metric:** BIC, exceedance probability (using mbb-vb-toolbox / VBA toolbox)

**Fitting method:** individual-level-fit (MLE using MATLAB fmincon, negative log-likelihood minimized per participant)

**Fitted data:** choice behavior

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** MVPA (multivariate pattern analysis / searchlight decoding) + univariate GLM (conjunction and contrast analyses)

**Analysis type:** both (whole-brain searchlight MVPA with inclusive masking; whole-brain univariate with conjunction/exclusive masking; ROI analyses on identified clusters)

**Contrasts:**

- Model 1: Good vs bad outcomes (cross-validated across gain/loss blocks) - identifies outcome-encoding regions
- Model 2: Gain vs loss block decoding - identifies block-specific effects (nuisance)
- Model 3: Full adaptation test - train G10 vs L-10, test L0 vs G0 (and vice versa)
- Model 4: Partial adaptation test - train G0 vs L-10, test G10 vs L0 (and vice versa)
- Model 5: Absolute value coding - SVR on G10, (G0+L0), L-10
- Univariate partial adaptation: G10 > L-10 inclusive masked by L0 > G0
- Univariate full adaptation: conjunction G10 > G0 and L0 > L-10, exclusive masked by G10 vs L0 and G0 vs L-10 differences
- Univariate absolute coding: G10 > G0 = L0 > L-10, exclusive masked by L0 vs G0 differences

**Key regions:** VS, putamen, striatum, vmPFC, mPFC, TPJ, STS, AI, IFG

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, STS, dlPFC, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Bilateral putamen | 24 | 8 | 14 |
| vmPFC | 4 | 34 | -22 |
| Left TPJ/pSTS | -54 | -44 | 6 |
| Left IFG | -44 | 20 | 14 |
| Ventral striatum | 12 | 6 | -9 |
| Posterior vmPFC | 9 | 30 | -9 |

## Study methodology, limitations and future directions

**Study design:** experiment (gain vs loss context blocks; obtained (own) vs observed (confederate/social) outcomes)

**Field of study:** Psychology, Neuroscience

**Method:** fMRI

**Population:** healthy adults (18–38)

**Sample size:** N = 21 (23 recruited, 2 excluded for excessive head motion; 11 female; mean age 25.3 years, range 18-38)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (A context-dependent relative Q-learning model best fit choices (BIC; exceedance probability 1.0), consistent with partial adaptation of value coding to the gain vs loss context; MVPA showed partially adaptive coding in striatum/vmPFC (obtained) and IFG/TPJ (observed).)

**Code / repository:** [http://mbb-team.github.io/VBA-](http://mbb-team.github.io/VBA-)

**Limitations (from the paper):**

- The time-frame over which adaptation occurs remains unknown and may be dependent on a number of external factors"
- participants received training before the experiment which "could have facilitated steady-state levels of (partial) adaptation"
- "we cannot rule out that observing punishments was rewarding to participants" (social comparison effects)

**Future directions (from the paper):**

- time-frame over which neural adaptation occurs remains unknown
- whether social comparison effects influence how observed outcomes are processed

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+context |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params: LOW confidence - no fitted mean values reported for any parameter (alpha, alpha_2, beta)
- social_param: MEDIUM confidence - alpha_2 is not exclusively social; it governs contextual adaptation for both self and observed outcomes
- effect_size: MEDIUM confidence - only F-statistics and classification accuracies reported; no standardized effect sizes (d, r, eta-squared)
- learning_mode target: MEDIUM confidence - participants learn stimulus-outcome associations (world), but the social observation component involves learning from another's outcomes which could also inform about the other's choice quality

## Task figure

![Task figure](../task_figures/aa792de35f80feb74.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `aa792de35f80feb74_s1` · [Open this study on the review website](../index.html#paper/burke2016a)
