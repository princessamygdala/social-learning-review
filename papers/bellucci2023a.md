# Bellucci & Park (2023)

**Neurocomputational mechanisms of biased impression formation in lonely individuals**

Bellucci, G., & Park, S. Q. (2023). Neurocomputational mechanisms of biased impression formation in lonely individuals. *Communications Biology*, *6*, 1118. https://doi.org/10.1038/s42003-023-05429-2

2023 · peer-reviewed journal · [DOI: 10.1038/s42003-023-05429-2](https://doi.org/10.1038/s42003-023-05429-2) · [code/repository](https://osf.io/raf5h/.UnthresholdedstatisticalmapswereuploadedtoNeuroVault.org)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** A negative first impression made subsequent dishonesty count for more and honesty count for less, so the impression became self-confirming even though the two advisers were equally honest overall. Lonelier participants showed a stronger version of this asymmetry along with reduced orbitofrontal engagement, tying loneliness to how social evidence is weighted rather than to a general learning problem.

**Research question (LLM generated):** Whether a first impression biases subsequent learning about someone's trustworthiness, and whether loneliness deepens that bias.

**Study focus (LLM generated):** Trust learning / impression formation — how first impressions and loneliness bias the integration of social information about others' trustworthiness during repeated social interactions.

**Task description:** Participants (advisees) played a card game with two advisers over 264 trials across 3 blocks; advisers gave advice about which card to pick, and participants received feedback about the adviser's honesty and their own monetary outcome, allowing trial-by-trial learning of each adviser's trustworthiness. Advisers' honesty changed across blocks (one initially honest, one initially dishonest) but was equated overall.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (adviser); adviser's honest/dishonest behavior in advice giving (social information revealed as feedback) |
| Target (learns about) | Other (adviser); adviser's trustworthiness (trait inference from repeated behavioral signals) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | tau_adviser1, tau_adviser2 (honesty learning rates), delta_adviser1, delta_adviser2 (dishonesty learning rates), β |
| θ, social parameter | $\tau$ |
| Y, fit to | choice behavior (advice-taking decisions) |

## Computational level

**Players:** Single agent (participant as advisee), multi-target (2 advisers; computerized but presented as real co-players)

**Agent constellation:** Dyadic-interactive [medium confidence] (Participant (advisee) learns about two advisers in parallel across 264 trials/3 blocks; each adviser's honesty is tracked and updated independently, so this is a small multi-partner setup rather than a single dyad, though the two advisers do not interact simultaneously with the participant in a single trial in the way a typical 'crowd' does. No explicit 'Keywords:' list found in the article text as extracted.)

**Topic (LLM generated):** Mentalizing and social inference; Advice, instruction and communicated information; Modulators and contexts of learning; Trait and impression learning; Trust and trustworthiness; Source credibility and expertise; Social exclusion and isolation

**Agent goal:**

- Prediction: Predicting whether the current adviser will be honest or dishonest about the card number on this trial.
- Inference: Inferring each adviser's underlying trustworthiness character trait from their accumulated honest and dishonest behavior, expressed in end-of-experiment trustworthiness judgments.
- Action / policy: Deciding whether to follow the adviser's communicated card number when picking one of the two covered cards.

**Partner type:** artificial (Advisers were introduced as co-players who came to the lab, drew lots for roles and chose avatars, but role assignment was rigged (participants were always advisee) and adviser honesty followed a fixed experimental schedule; 78% of participants reported believing they played with real others.)

**Setting:** lab

**Stimuli:** Avatars representing advisers, card numbers (1–9 except 5), binary social feedback (honest/dishonest), binary nonsocial feedback (win/loss; green/red circles)

### Main results and effect sizes

- First impressions biased advice-taking behavior across blocks (adviser × block interaction: F(2,68) = 6.03, p = 0.003, $\eta_p^2$ = 0.08)
- Participants took less advice overall from initially dishonest advisers despite equal honesty rates (t(34) = −3.85, p < 0.001, Cohen's d = 0.65)
- Negative first impressions induced a negativity bias in information weighting (dishonesty weighted more strongly for initially dishonest advisers: t(34) = −2.74, p = 0.010, Cohen's d = 0.46)
- Loneliness correlated with more negative general expectations of others' trustworthiness (r(31) = −0.35, p = 0.045)
- Loneliness correlated with stronger negativity bias for initially dishonest advisers (r(31) = 0.43, p = 0.012)
- Reduced OFC activity fully mediated the relationship between loneliness and the negativity bias (indirect effect significant via bootstrap, direct effect c': $\beta$ = 0.01, SE = 0.01, p = 0.491)
- OFC classified adviser identity by initial impression (accuracy = 60%, p = 0.015)
- Stronger OFC-TPJ coupling associated with more positive trustworthiness judgments of initially dishonest advisers (r(33) = 0.34, p = 0.045), moderated by loneliness ($\beta$ = 0.30(0.15), 89% HDI [0.04, 0.57])

**Effect sizes:**

- $\eta_p^2$ = 0.08 (adviser × block interaction); Cohen's d = 0.65 (overall advice-taking difference); Cohen's d = 0.46 (negativity bias for initially dishonest); Cohen's d = 0.39 (dishonest weighting by impression); r = −0.35 (loneliness × expectations); r = 0.43 (loneliness × negativity bias); r = −0.55 (OFC activity × negativity bias); r = 0.48 (OFC activity × loneliness); $\beta$ = −0.48 (Bayesian regression OFC → loneliness, 89% HDI [−0.75, −0.22])

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (adviser) [social] |
| Source content | action/policy (honesty/dishonesty in advice giving) [social] |
| Target type | other (adviser) [social] |
| Target content | state (mental state; trustworthiness trait) [social] |

## Algorithmic level

**Winning model:** Impression-dependent belief updating model with 2 social learning rates per adviser ($\tau$ = honesty LR, $\delta$ = dishonesty LR) + 1 $\beta$ (inverse temperature). M7.  Formula: $V_t = V_{t-1} + \tau \cdot S_t \cdot \mathbf{1}_t + \delta \cdot S_t \cdot (1 - \mathbf{1}_t)$  where \$V_t\$ = subjective value of trusting adviser on trial t; \$S_t\$ = social surprise signal (\$I_t - V_{t-1}\$); $\mathbf{1}_t$ = indicator function (1 if honest, 0 if dishonest); $\tau$ = honesty learning rate; $\delta$ = dishonesty learning rate. Choices via softmax: $p_t = (1 + e^{-\beta V_{t-1}})^{-1}$.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (impression-dependent social belief updating)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- $\tau$ (honesty learning rate) [S] — estimated separately per adviser; controls weighting of honest social information; mean fitted value not reported in main text
- $\delta$ (dishonesty learning rate) [S] — estimated separately per adviser; controls weighting of dishonest social information; mean fitted value not reported in main text
- $\beta$ (inverse temperature) — captures choice noise; mean fitted value not reported in main text
- Negativity bias operationalized as $\delta - \tau$ (not a free parameter, derived)

**Update rule (LLM generated):**

$$
V_t = V_{t-1} + \tau  S_t 1_t + \delta  S_t (1 - 1_t)
$$

**Social term (LLM generated):**

$$
V_t = V_{t-1} + \tau  S_t 1_t + \delta  S_t (1 - 1_t)
$$

**Social parameter(s):** $\tau$ (honesty learning rate) and $\delta$ (dishonesty learning rate) — separate learning rates for positive (honest) and negative (dishonest) social information from the adviser. Their difference ($\delta - \tau$) indexes the negativity bias in impression formation.

**Social parameter, fitted value:** $\tau$

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 | RW (single LR, no social/nonsocial distinction) | not specified exactly | AIC + BMS exceedance probability |
| M2 | RW (single LR, social info only) | not specified exactly | AIC + BMS exceedance probability |
| M3 | RW (single LR, nonsocial info only) | not specified exactly | AIC + BMS exceedance probability |
| M4 | RW (2 LRs by nonsocial info type, no social distinction) | not specified exactly | AIC + BMS exceedance probability |
| M5 | RW (1 LR, social info type distinguished) | not specified exactly | AIC + BMS exceedance probability |
| M6 | RW (1 LR, social info type distinguished, variant) | not specified exactly | AIC + BMS exceedance probability |
| M7 (WINNING) | RW (2 social LRs: τ honesty, δ dishonesty) | 5 (2 LRs × 2 advisers + 1 β) | AIC + BMS exceedance probability |
| M8 | RW (2 LRs, social + nonsocial distinguished) | not specified exactly | AIC + BMS exceedance probability |
| M9 | RW (2 LRs, social + nonsocial distinguished, variant) | not specified exactly | AIC + BMS exceedance probability |
| M10 | RW (4 LRs, social × nonsocial fully crossed) | not specified exactly | AIC + BMS exceedance probability |

**Comparison metric:** AIC (transformed to log model evidence: -AIC/2) + random-effects Bayesian model selection (exceedance probability via spm_BMS)

**Fitting method:** individual-level-fit (MLE, AIC computed per participant; then group-level BMS)

**Fitted data:** choice behavior (advice-taking decisions)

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
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) + PPI (psychophysiological interaction) + MVPA (multivariate classification/regression)

**Analysis type:** both (whole-brain analyses with small-volume correction for OFC)

**Contrasts:**

- Positive social surprise signals > baseline (bilateral TPJ, OFC, PCC
- cFWE < 0.05, cluster-forming p < 0.001)
- Negative social surprise signals > baseline (lateral PFC, inferior parietal lobule
- cFWE < 0.05, cluster-forming p < 0.001)
- Negativity bias × feedback regressor (reduced OFC and caudate
- cFWE < 0.05, cluster-forming p < 0.005)
- Loneliness × feedback regressor for initially dishonest adviser (reduced OFC
- cFWE_svc < 0.05)
- OFC seed PPI: OFC–TPJ coupling during social information encoding (cFWE_svc < 0.05)
- MVPA: OFC activity classified adviser identity by initial impression (accuracy = 60%, p = 0.015)

**Key regions:** caudate, lPFC, OFC, PCC, TPJ, parietal

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| OFC (loneliness × negativity bias mediation) | −14 | 26 | −10 |

## Study methodology, limitations and future directions

**Study design:** mixed (first-impression valence via initially honest vs initially dishonest advisers, with honesty schedule reversing across blocks; within-subject, combined with loneliness individual differences)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (20–45)

**Sample size:** N = 35 (25 female; age: 22.37 ± 2.62 M ± SD); all right-handed, no neurological/psychiatric history; N = 33 for questionnaire-based analyses (2 lost due to technical problems). UCLA loneliness scores: M = 28.52, SD = 6.84, range 20–45.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The negativity bias (asymmetric weighting of dishonest vs honest information) depended on first-impression valence and scaled with loneliness, and reduced OFC activity mediated the loneliness-to-negativity-bias relationship.)

**Code / repository:** [https://osf.io/raf5h/.UnthresholdedstatisticalmapswereuploadedtoNeuroVault.org](https://osf.io/raf5h/.UnthresholdedstatisticalmapswereuploadedtoNeuroVault.org)

**Limitations (from the paper):**

- A potential limitation of this study is that we did not manipulate subjective feelings of loneliness"
- authors note that advanced statistical methods like stratified sampling with a longitudinal approach should be employed to isolate loneliness dynamics from personality/psychoses
- difficulty testing how biases lead to overly negative social expectations over time.

**Future directions (from the paper):**

- In future work especially with bigger samples, additional, advanced statistical methods like stratified sampling with a longitudinal approach should be employed to more closely isolate the operating dynamics of loneliness from other factors (e.g. personality, psychoses).
- Future work should test how the biases in learning and impression formation highlighted in the current work lead to the emergence of overly negative social expectations in lonely individuals, and study their temporal dynamics.
- Loneliness should be treated like other clinical disorders such as depression and anxiety and hence investigated by using a combination of questionnaire-based assessments, ecological social paradigms and computational modeling.
- This study provides evidence for loneliness as a promising behavioral and neural marker for predictions of the onset of clinical symptoms such as depression with the potential of new research avenues for basic and clinical investigations.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- `coordinates_peak`: LOW — only 1 of multiple reported coordinates available in main text; rest in Supplementary Tables S1 & S2 (not accessible)
- `model_params` (mean fitted values): LOW — not reported in main text
- `all_models_tested` (n_params for M1–M6, M8–M10): MEDIUM — exact parameter counts not specified for most models; only M7 structure clearly described
- `wc_guidelines` rule 8: MEDIUM — cross-validation was on neural decoding, not behavioral model validation per se

---

Study ID `a0c8ea17d52248403_s1` · [Open this study on the review website](../index.html#paper/bellucci2023a)
