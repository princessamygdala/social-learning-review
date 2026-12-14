# Vicente et al. (2023)

**Intra- and inter-brain synchrony oscillations underlying social adjustment**

Vicente, U., Ara, A., & Marco-Pallarés, J. (2023). Intra- and inter-brain synchrony oscillations underlying social adjustment. Scientific Reports, 13, 11211. https://doi.org/10.1038/s41598-023-38292-6

2023 · peer-reviewed journal · [DOI: 10.1038/s41598-023-38292-6](https://doi.org/10.1038/s41598-023-38292-6)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI / EEG / hyperscanning · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How do intra- and inter-brain oscillatory synchronization mechanisms (theta, alpha, beta bands) support spontaneous behavioral convergence toward a peer's estimate in a dyadic cooperative estimation task?

**Study focus (LLM generated):** Spontaneous social conformity / behavioral convergence in a dyad: how one member of a dyad adjusts a perceptual estimate toward a peer's estimate over repeated feedback, and the intra- and inter-brain oscillatory phase synchrony accompanying that adjustment and the associated reinforcement-learning prediction errors.

**Task description:** Thirty-six participants, in 18 co-present but visually separated dyads, each estimated the position of a red dot on a numbered line, then saw both their own and their partner's estimate as feedback, and repeated the identical trial twice more (feedbacks FB1, FB2, FB3) with EEG recorded simultaneously from both members. Changing one's estimate toward the partner was neither instructed nor rewarded, so any convergence was spontaneous; dyads first completed an unrecorded hour of cooperative tasks to pre-activate cooperative tendencies.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (dyadic peer); the peer's displayed numeric estimate and whether the dyad's responses converged (a joint quantity of both members' responses) |
| Target (learns about) | other (peer); expected convergence / willingness of the peer to cooperate and adjust on the next repetition |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), τ (softmax stochasticity / inverse-temperature-like parameter, 0 < τ <= 2) |
| Y, fit to | choice behavior — specifically the participant's trial-by-trial binary convergence 'choice' (whether the response moved toward the peer), derived by the experimenters from the numeric estimates rather than being a directly recorded categorical choice. Model-derived prediction errors were then correlated with EEG phase-synchrony (inter-site phase clustering) values, but the EEG was not itself fitted by the model. |

## Computational level

**Players:** Multi-agent (dyad), symmetric — 18 dyads of two real human peers; each participant is both the learner and the other's social target. No experimenter-controlled or automated partner.

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Norms, conformity and collective influence; Social exchange; Conformity and majority influence; Cooperation, collaboration and coordination

**Agent goal:**

- Prediction: Predicting the peer's adjustment toward convergence on the next repetition of the same trial: Rescorla-Wagner Q-values with reward defined as convergent choice (M1), relative adjustment (M2) or change in degree of convergence (M3), with prediction errors related to theta-band phase synchrony.
- Action / policy: Selecting whether to keep or shift one's own numeric estimate of the dot position toward the peer's estimate on the second and third repetitions (softmax over Q-values with temperature bounded at 2).

**Partner type:** human (Each participant was paired with a real co-present peer (18 dyads of two adults) who made the same estimates simultaneously; both members' estimates were shown at each feedback.)

**Setting:** lab

**Stimuli:** Horizontal or vertical lines with two numeric endpoint labels (range 0-150, endpoints 40-50 units apart) and a red dot placed above the line; feedback screens displaying both participants' numeric estimates. No monetary or point outcomes per trial.

### Main results and effect sizes

- Intra-brain phase synchrony increased at the first adjustment (FB2-FB1) in the alpha band, 0-500 ms: 114/300 electrode-pair connections credible by the HDI(95%)+ROPE rule; a smaller alpha effect persisted at 500-1000 ms (4/300 connections).
- Inter-brain synchrony at the first adjustment (FB2-FB1) was credibly and negatively related in the beta band at 0-500 ms (9/625 connections), with a further alpha inter-brain effect at 500-1000 ms (2/625 connections), between right frontocentral and right parietal sensors.
- No credible synchrony change was found for the second adjustment (FB3-FB2) in any band in the direct feedback contrast, and the adjustment-level interaction (FBrep x Adjustment, high-high vs low-low) yielded no credible effects in any band or time window.
- Reinforcement-learning prediction error correlated positively with theta-band intra-brain synchrony at the second adjustment (FB3-FB2), 0-500 ms, for Model 1 (14/300 connections) and Model 3 (6/300 connections), mainly frontal (F8, Fp2) plus a centroparietal cluster; Model 2 showed no credible relationship in either time window.
- Model comparison: BIC(M1) = 275.38, BIC(M2) = 285.26, BIC(M3) = 274.98. Pairwise Tukey contrasts on log-likelihood: M1-M2 estimate = -9.884 (SE = 3.2, df = 70, t = -3.089); M1-M3 estimate = 0.401 (SE = 3.2, df = 70, t = 0.125); M2-M3 estimate = 10.284 (SE = 3.2, df = 70, t = 3.215). M1 and M3 are statistically indistinguishable; both differ from M2.

**Effect sizes:**

- The paper reports no standardized effect sizes (no Cohen's d, r, eta-squared, standardized beta, R-squared, or Bayes factors). Available quantities are: BIC values (M1 = 275.38, M2 = 285.26, M3 = 274.98); Tukey contrast estimates on log-likelihood with SE and t-ratios (M1-M2 = -9.884, SE = 3.2, t = -3.089; M1-M3 = 0.401, SE = 3.2, t = 0.125; M2-M3 = 10.284, SE = 3.2, t = 3.215); and counts of connections meeting the HDI(95%)+ROPE criterion (alpha intra-brain 114/300 and 4/300; beta inter-brain 9/625; alpha inter-brain 2/625; theta-PE 14/300 for M1 and 6/300 for M3). Connectivity results are reported as counts of credible connections rather than as effect magnitudes.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the dyadic peer) — the reward term is computed from the pair's responses jointly, so the source is in part **joint** [social] |
| Source content | action/policy (the peer's numeric estimate and whether the peer moved toward the participant); operationalized as a **joint** convergence outcome of both members' responses [social] |
| Target type | other (the peer) [social] |
| Target content | action/policy (expected willingness of the peer to converge / cooperate on the next repetition) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner delta rule with softmax (alpha, tau), applied to a binary convergence outcome. No single model is designated the winner by the authors. M3 has the numerically lowest BIC (274.98) but is statistically indistinguishable from M1 (274.98 vs 275.38; Tukey M1-M3 t = 0.125); both beat M2. M1 and M3 are the two models whose prediction errors tracked theta synchrony.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule value updating: Q_t+1(k) = Q_t(k) + alpha * [r_t - Q_t(k)]) with a softmax action-selection rule

**Class:** prediction error learning (trial-by-trial value updating of expected peer convergence), with the resulting prediction error used as a single-trial regressor against EEG phase synchrony

**MB / MF / Bayesian:** MF (model-free Rescorla-Wagner value updating; no transition or partner model is inferred)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate) and tau (softmax stochasticity parameter, described by the authors as 'temperature' but defined so that tau = 0 is fully random and tau = infinity fully deterministic, i.e. functioning as an inverse temperature; bounded 0 < tau <= 2 following Zhang et al., 2020). Both estimated per participant by non-linear optimization (MATLAB fmincon). No fitted values, means, ranges or distributions are reported anywhere in the paper. The reward term r is not a free parameter: it is fixed by the experimenters' three definitions (M1/M2/M3).

**Update rule (LLM generated):**

$$
Q^k_{t+1} = Q^k_t + \alpha  \times  [r_t - Q^k_t]
$$

**Social term (LLM generated):**

```text
No separate social parameter; the social content is the reward definition r_t: M1 r = 1 for a choice that maintains or pursues convergence with the peer's response, −1 otherwise; M3 r = 1 for an increase in (or maintained maximal) dyadic convergence, −1 for a decrease, 0 for unchanged non-maximal convergence (Methods, 'Reinforcement learning analysis')
```

**Social parameter(s):** No parameter is formally labeled social by the authors. The social content sits entirely in the reward term r, which is defined over the dyad's convergence: in M1, r encodes whether the participant's action pursued convergence with the peer; in M3, r encodes whether dyadic convergence increased. Alpha therefore indexes the rate at which expectations about the peer's convergence behavior are updated, and the resulting prediction error is the social-learning quantity correlated with theta synchrony. No fitted values reported.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 (reward = pursuit of convergence) | Rescorla-Wagner + softmax | 2 | BIC = 275.38 |
| M2 (reward = relative degree of adjustment) | Rescorla-Wagner + softmax | 2 | BIC = 285.26 |
| M3 (reward = degree of dyadic convergence) | Rescorla-Wagner + softmax | 2 | BIC = 274.98 |

**Comparison metric:** BIC (BIC = -2*logL + k_m*log(T)), plus Tukey pairwise contrasts on the per-participant log-likelihood scores (df = 70)

**Fitting method:** individual-level-fit (learning rate and tau optimized per participant by non-linear optimization, MATLAB fmincon, maximizing log-likelihood)

**Fitted data:** choice behavior — specifically the participant's trial-by-trial binary convergence 'choice' (whether the response moved toward the peer), derived by the experimenters from the numeric estimates rather than being a directly recorded categorical choice. Model-derived prediction errors were then correlated with EEG phase-synchrony (inter-site phase clustering) values, but the EEG was not itself fitted by the model.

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
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (no fMRI; the study is EEG hyperscanning. The EEG analysis is model-based in the sense that single-trial RL prediction errors were entered as regressors against inter-site phase clustering, analyzed with a two-level frequentist-then-Bayesian mixed-effects procedure)

**Analysis type:** N/A (no fMRI). EEG sensor-space, effectively exhaustive rather than ROI-based: all electrode pairs excluding mastoids were tested (300 intra-brain connections, 625 inter-brain connections) in a mass-univariate first level.

**Contrasts:**

- FB2-FB1 (first adjustment), 0-500 ms: increased intra-brain alpha coherence (114/300 connections credible)
- FB2-FB1, 500-1000 ms: increased intra-brain alpha coherence (4/300 connections)
- FB2-FB1, 0-500 ms: negative inter-brain beta coherence (9/625 connections)
- FB2-FB1, 500-1000 ms: increased inter-brain alpha coherence (2/625 connections, right frontocentral to right parietal)
- FB3-FB2 (second adjustment): no credible effect in the direct feedback contrast in any band
- FBrep x PE, FB3-FB2, 0-500 ms: increased intra-brain theta coherence for M1 (14/300) and M3 (6/300), frontal (F8, Fp2) plus centroparietal
- nothing for M2
- FBrep x Adjustment (high-high vs low-low, FB3-FB2): no credible effect in any band or time window

**Key regions:** Sensor-space only (25 scalp electrodes, no source localization). Widespread intra-brain alpha coupling at the first adjustment, becoming restricted to fronto-centro-parietal sensors in the later window; inter-brain beta coupling at frontocentral and centroparietal sensors; inter-brain alpha coupling between right frontocentral and right parietal sensors; prediction-error-related theta coupling at right frontal sensors (F8, Fp2) plus a centroparietal cluster.

### Peak coordinates (MNI)

N/A (no neuroimaging). EEG hyperscanning at the scalp-electrode level with a Surface Laplacian filter and no source reconstruction; results are reported as electrode-pair connections (e.g. F8, Fp2), so no MNI or Talairach coordinates exist in the paper, and there is no supplement.

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** EEG hyperscanning (dual 25-channel EEG, ANT Neuro ASALab, 1024 Hz; inter-site phase clustering connectivity in theta 4-8 Hz, alpha 8-13 Hz, beta 13-25 Hz) combined with computational reinforcement-learning modeling of behavior. No fMRI.

**Population:** healthy adult volunteers (general community sample) (19-53 years (median 24))

**Sample size:** N = 36 (18 dyads; 20 women, 16 men, randomly assigned to dyads); median age 24 years, range 19-53. Healthy adult volunteers, paid a flat 30 euros. No subgroup breakdown and no exclusions are reported.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Although convergence was neither instructed nor directly induced, participants could feel that they should conform, likely due in part to the task structure (three repetitions of the same trial)
- the high number of statistical tests performed in each condition and frequency (multiple-comparisons problem), which the two-level approach attenuates but, because of the hybrid use of a frequentist approach in the first level, does not completely mitigate
- independent replications are necessary to further support or refute these results
- the purposeful choice of a dichotomous measure to guide the temporal difference in reward computation is acknowledged as a simplification of the participants' regimes of expectations
- reaction times and delays between the two participants' responses could influence the connectivity associated with the RL model but could not be straightforwardly interpreted in this design
- other individual differences have not been considered
- the number of trials for a RL model is limited, as evidenced by the high BIC values
- the mechanical nature of the inter-brain phase synchrony still needs to be clarified.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source |
| Neural | shared |

## Fields flagged low or medium confidence

- winning_model (LOW): the authors never name a winner; M3 has the lowest BIC but is statistically indistinguishable from M1, and both are carried forward into the EEG analysis. Any single choice is an interpretation, not a statement of the paper. | model_params (MEDIUM for identity, LOW for values): parameter names and bounds are stated, but no fitted values are reported, so the parameter column carries no numbers. | data_type_fit_to (MEDIUM): the paper says alpha and tau were optimized per participant with a softmax choice rule, which implies fitting to the binary convergence classification, but it never states explicitly what likelihood the optimization maximized. | model_mb_mf (MEDIUM): inferred from the Rescorla-Wagner form; the paper does not use MB/MF terminology. | wc_rule1 (MEDIUM): the task plausibly engages spontaneous conformity, but no behavioral convergence result is reported to demonstrate that it did. | wc_rule2 (MEDIUM): three models are compared, but they differ only in the definition of the reward term, not in learning architecture, so the range of competing hypotheses is narrow. | effect_size (HIGH that none are reported): confirmed absent throughout the full text. | analysis_type and fmri_model_type (HIGH): no fMRI anywhere in the paper. | citation author name (MEDIUM): the article byline reads 'Unai Vicente', while the project record lists 'Vicente Guirado, Unai'; the byline form is used here.

---

Study ID `08842a5041099adcc_s1` · [Open this study on the review website](../index.html#paper/vicente2023a)
