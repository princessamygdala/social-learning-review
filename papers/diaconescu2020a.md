# Diaconescu et al. (2020)

**Hierarchical Bayesian models of social inference for probing persecutory delusional ideation**

Diaconescu, A. O., Wellstein, K. V., Kasper, L., Mathys, C., & Stephan, K. E. (2020). Hierarchical Bayesian models of social inference for probing persecutory delusional ideation. Journal of Abnormal Psychology, 129(6), 556-569. https://doi.org/10.1037/abn0000500

2020 · peer-reviewed journal · [DOI: 10.1037/abn0000500](https://doi.org/10.1037/abn0000500)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 8

Tags: preregistered, behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether individuals with high versus low persecutory delusional ideation differ in hierarchical Bayesian belief updating about an adviser's fidelity and intentions under volatility, and whether these differences depend on a dispositional versus situational framing of misleading advice.

**Study focus (LLM generated):** Social inference about an adviser's intentions/fidelity (learning from advice) under volatility, related to subclinical persecutory delusional ideation; effect of dispositional versus situational framing of the causes of misleading advice

**Task description:** Participants played a probabilistic binary lottery in which they predicted on each of 210 trials which color (blue or green) would win, using two simultaneously presented sources of information: a non-social pie-chart cue giving the outcome probability and advice from a videotaped, better-informed human adviser holding up a blue or green card. Advice validity changed across stable and volatile phases, and a between-subjects framing manipulation described misleading advice as reflecting either the adviser's own intentions (dispositional frame) or the rules of the game (situational frame); correct predictions accumulated points toward silver (CHF 10) and gold (CHF 20) bonuses.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (videotaped human adviser); the adviser's recommendation and its trial-wise accuracy, integrated with a non-social pie-chart cue |
| Target (learns about) | other (the adviser); the adviser's fidelity/intentions and their volatility, and the current lottery outcome |
| f, model | hierarchical Gaussian filter |
| θ, parameters | κ, ω2, ω3, μ2(k=0), μ3(k=0), ζ (advice weight), ν (inverse decision temperature) |
| Y, fit to | choice behavior (trial-wise binary decisions to follow or go against the advice across 210 trials) |

## Computational level

**Players:** Single agent (participant), dyadic (one pre-recorded human adviser); between-subjects groups: high vs. low persecutory delusional ideation x dispositional vs. situational frame

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Advice, instruction and communicated information; Mentalizing and social inference; Uncertainty and change; Advice taking; Source credibility and expertise; Social cue integration; Intention and goal inference; Trust and trustworthiness; Belief and knowledge inference; Uncertainty and change

**Agent goal:**

- Prediction: Predicting on each trial which colour (blue or green) wins the lottery by combining the pie-chart probability with the current belief that the adviser's recommendation is correct.
- Inference: Inferring the adviser's fidelity (tendency to give helpful versus misleading advice) and how quickly the adviser's intentions are changing (volatility), from trial-wise advice accuracy, via hierarchically coupled HGF states.
- Evaluation: Evaluating how much weight to give the social advice relative to the non-social cue when deciding (response-model parameter zeta), modulated by estimated adviser volatility.

**Partner type:** human (A single adviser presented in pre-recorded videos 'recorded from face-to-face interactions (Diaconescu et al., 2014)', i.e. a real person who had been incentivized to help or mislead; advice validity across the 210 trials followed a fixed schedule with stable and volatile phases identical for all participants. No live interaction. Coded human for consistency with earlier codings of the same Diaconescu paradigm; the fixed validity schedule makes this borderline with artificial.)

**Setting:** lab

**Stimuli:** Video clips of a human adviser holding up a blue or green card; pie chart indicating outcome probabilities (50:50, 55:45, 65:35); binary color outcomes; points/monetary bonus feedback

### Main results and effect sizes

- Random-effects Bayesian model selection: the classical three-level HGF with volatility-influenced decision noise and the social weighting parameter zeta (Model 1) won across both groups (posterior model probability p(r|y) = 0.5646; protected exceedance probability PXP = 1); the same model won in each group separately (low PD: p(r|y) = 0.5791, PXP = 1; high PD: p(r|y) = 0.5785, PXP = 1)
- Family-level inference: the HGF perceptual-model family had highest evidence (p(r|y) = 0.7127, PXP = 1), and the integrated response-model family (both advice and cue weighted by zeta) outperformed advice-only and cue-only families (p(r|y) = 0.9763, PXP = 1)
- Significant Group x Frame interaction for the evolution rate (tonic log-volatility) parameter omega_2 (F(1, 150) = 4.75), with lower and less frame-differentiated values in the high PD group; main effect of frame with larger belief updates in the dispositional frame (F(1, 150) = 6.12); no main effect of group (F(1, 150) = 0.11)
- Significant Group x Frame interaction for the social weighting parameter zeta (F(1, 150) = 6.58), high PD scorers showing similar zeta across frames; main effect of frame, with reduced weighting of advice in the dispositional frame (F(1, 150) = 10.49); no main effect of group (F(1, 150) = 0.76)
- No main effects or interaction for the initial prior belief about adviser fidelity mu_2(k=0) (group: F(1, 150) = 0.28; frame: F(1, 150) = 1.56; interaction: F(1, 150) = 1.16), contrary to the prespecified prediction
- Exploratory analysis of second-level belief precision: significant Group x Frame interaction (F(1, 147) = 7.05), main effect of frame (F(1, 147) = 4.93), main effect of task phase (F(2, 294) = 221.82), and a three-way Group x Frame x Phase interaction (F(2, 294) = 3.98); Phase x Condition (F(2, 294) = 3.73) and Phase x Group (F(2, 294) = 1.49) were not significant
- No group difference in decision noise (inverse temperature nu), i.e. no evidence of increased response stochasticity in high PCL scorers (statistics not reported for this comparison)

**Effect sizes:**

- No standardized effect sizes (d, eta-squared, r, R-squared, BF) are reported for the ANOVA results; the paper reports F statistics with degrees of freedom only. Model comparison is reported as posterior model probabilities and protected exceedance probabilities: winning model p(r|y) = 0.5646, PXP = 1; HGF perceptual family p(r|y) = 0.7127, PXP = 1; integrated response family p(r|y) = 0.9763, PXP = 1. An a priori power analysis assumed a moderate effect of Cohen's f = 0.25 (from Diaconescu et al., 2014), which is a design assumption rather than an observed effect size.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (a more informed human adviser, presented via pre-recorded video), combined with non-social world source (a pie-chart cue) -> **joint** (social other + non-social world) [social] |
| Source content | action/policy (the adviser's card recommendation) combined with outcome (the revealed lottery color, which determines whether the advice was accurate) -> **joint** (action/policy + outcome) [social] |
| Target type | other (the adviser), with a concurrent non-social target (world: the lottery outcome) -> **joint** [social] |
| Target content | state (mental state; the adviser's fidelity, i.e. tendency to give helpful advice, and the volatility of the adviser's intentions), with a concurrent non-social outcome prediction (which color will win) -> **joint** [social] |

## Algorithmic level

**Winning model:** Three-level HGF (perceptual: kappa, omega_2, omega_3, mu_2(k=0), mu_3(k=0)) with an integrated belief-to-response model weighting advice vs. cue by zeta and a volatility-modulated sigmoid decision rule (nu)

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** Hierarchical Gaussian Filter (three-level hierarchical Bayesian filter with Gaussian random walks; variational approximation to Bayesian inference)

**Class:** Precision-weighted belief updating about a partner's hidden state, with weighted integration of social and non-social information at the decision stage

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- Winning model (M1), mean MAP estimates (SD) from Table 6. Perceptual model: kappa = 0.96 (0.46) [S] coupling between the second (adviser fidelity) and third (volatility of the adviser's intentions) levels; omega_2 = -6.76 (3.03) [S] evolution rate / tonic log-volatility governing the magnitude of belief updates about the adviser's fidelity; omega_3 = -5.71 (1.35) metavolatility, evolution rate of the volatility level; mu_2(k=0) = 0.48 (0.41) [S] initial belief about adviser fidelity; mu_3(k=0) = 0.86 (0.47) initial belief about volatility. Response model: zeta = 0.49 (0.23) [S] weight of the social advice relative to the non-social pie-chart cue in the belief-to-response mapping; nu = 8.15 (8.00) inverse decision temperature, modulated trial-wise by the estimated adviser volatility exp(-mu_3(k-1)). Note the paper uses both a zeta-like glyph and a further glyph for the advice weight in Equation 8; both denote the same social weighting parameter. n_params for M1 = 7.

**Update rule (LLM generated):**

```text
p(x_1 | x_2) = s(x_2)^{x_1} (1 − s(x_2))^{1−x_1} = Bernoulli(x_1; s(x_2)) (Eq. 1); s(x) = 1/(1 + exp(−x)) (Eq. 2); p(x_2^(k) | x_2^(k−1), x_3^(k), κ, ω_2) = N(x_2^(k); x_2^(k−1), exp(κ x_3^(k) + ω_2)) (Eq. 3); p(x_3^(k) | x_3^(k−1), ω_3) = N(x_3^(k); x_3^(k−1), exp(ω_3)) (Eq. 4); Δμ_i^(k) ∝ (π̂_{i−1}^(k) / π_i^(k)) δ_{i−1}^(k) (Eq. 5) (Method, 'Perceptual models' and 'Model inversion: The update equations', p. 560)
```

**Social term (LLM generated):**

$$
b^(k) = \zeta  \mu _1^(k) + (1 - \zeta ) c^(k)
$$

**Social parameter(s):** zeta - weight assigned to the adviser's advice relative to the non-social cue in the belief-to-response mapping (value in [0,1]; mean 0.49); omega_2 - evolution rate determining how rapidly beliefs about the adviser's fidelity are updated (mean -6.76), interpreted as belief rigidity about the adviser's intentions; mu_2(k=0) - initial prior belief about the adviser's fidelity (mean 0.48); kappa - coupling of the adviser's fidelity to the estimated volatility of the adviser's intentions (mean 0.96)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M1 HGF (3-level) + integrated response model (advice and cue, zeta free) | Hierarchical Gaussian Filter | 7 | random-effects BMS posterior model probability p(r\|y) = 0.5646, PXP = 1 (WINNER) |
| M2 HGF (3-level) + advice-only response model | Hierarchical Gaussian Filter | 6 | p(r\|y) = 0.0312 |
| M3 HGF (3-level) + cue-only response model | Hierarchical Gaussian Filter | 6 | p(r\|y) = 0.0193 |
| M4 HGF with constant drift (hostility bias) + integrated response model | Hierarchical Gaussian Filter with drift | 8 | p(r\|y) = 0.1486 |
| M5 HGF with drift + advice-only | Hierarchical Gaussian Filter with drift | 7 | p(r\|y) = 0.0060 |
| M6 HGF with drift + cue-only | Hierarchical Gaussian Filter with drift | 7 | p(r\|y) = 0.0067 |
| M7 Mean-reverting HGF (AR1; attractor state m_2) + integrated response model | Mean-reverting hierarchical Gaussian Filter (AR1) | 9 | p(r\|y) = 0.0695 |
| M8 Mean-reverting HGF (AR1) + advice-only | Mean-reverting hierarchical Gaussian Filter (AR1) | 8 | p(r\|y) = 0.0063 |
| M9 Mean-reverting HGF (AR1) + cue-only | Mean-reverting hierarchical Gaussian Filter (AR1) | 8 | p(r\|y) = 0.0083 |
| M10 Two-level (non-volatility) HGF + integrated response model | Non-hierarchical/two-level Bayesian (HGF without volatility level) | 5 | p(r\|y) = 0.0574 |
| M11 Two-level HGF + advice-only | Non-hierarchical/two-level Bayesian | 4 | p(r\|y) = 0.0071 |
| M12 Two-level HGF + cue-only | Non-hierarchical/two-level Bayesian | 4 | p(r\|y) = 0.0083 |
| M13 Sutton (1988) reinforcement learning with adaptive learning rate + integrated response model | Reinforcement learning (adaptive learning rate) | 4 | p(r\|y) = 0.0207 |
| M14 Sutton + advice-only | Reinforcement learning (adaptive learning rate) | 3 | p(r\|y) = 0.0059 |
| M15 Sutton + cue-only | Reinforcement learning (adaptive learning rate) | 3 | p(r\|y) = 0.0083 |
| M16 Rescorla-Wagner (fixed learning rate alpha) + integrated response model | Rescorla-Wagner | 4 | p(r\|y) = 0.0175 |
| M17 Rescorla-Wagner + advice-only | Rescorla-Wagner | 3 | p(r\|y) = 0.0059 |
| M18 Rescorla-Wagner + cue-only | Rescorla-Wagner | 3 | p(r\|y) = 0.0059 |

**Comparison metric:** Random-effects Bayesian model selection (Stephan et al., 2009): posterior model probabilities p(r|y) and protected exceedance probabilities (PXP); plus family-level inference (Penny et al., 2010) over the six perceptual-model families and three response-model families

**Fitting method:** individual-level-fit (maximum a posteriori estimates using the meta-Bayesian framework of Daunizeau et al. (2010) and the HGF toolbox v5.1, TAPAS), followed by group-level random-effects Bayesian model selection

**Fitted data:** choice behavior (trial-wise binary decisions to follow or go against the advice across 210 trials)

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A - no neuroimaging

**Key regions:** N/A - no neuroimaging

### Peak coordinates (MNI)

N/A - no neuroimaging

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural

**Population:** General population, prescreened subclinical extreme groups on persecutory delusional ideation (high vs. low Paranoia Checklist Frequency scorers); no clinical diagnosis (Adults, 18 years or older (inclusion criterion); exact age range and mean not reported in this article)

**Sample size:** N = 151 analyzed (70 high persecutory delusion group, after excluding 8 of 78 invited; 81 low persecutory delusion group), drawn from 1,145 prescreened general-population volunteers, of whom 340 completed a second questionnaire 4 weeks later and 162 with consistent group assignment were invited. Cells were balanced for age, education, and sex; inclusion required age 18 or older and fluent German. Exact age range, mean age, and sex breakdown are not reported in this article (reported in Wellstein et al., 2019).

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (partial) - hypotheses and analysis procedures were specified in a time-stamped analysis plan stored on an institutional GitLab before data analysis (https://gitlab.ethz.ch/sibak), where the analysis code is also available; this is not a public preregistration registry entry

**Code / repository:** not reported

**Limitations (from the paper):**

- "our results do not explicitly support models of paranoia that rely specifically on abnormalities in social inference, as opposed to inferential abnormalities that may affect complex cognitive processes in general, including social cognition"
- "To examine this issue in more detail for our paradigm, a control task with environmental volatility but without intentionality is needed"
- "Future studies will be needed to clarify whether the maladaptive inferential processes identified here are specific to the social domain, that is, tracking the adviser's changing intentions"
- "Another limitation of the current study is that not all parameters of our winning model could be recovered well (online supplemental Figures S2 and S4)... the estimated coupling and metavolatility parameters were closely distributed around their prior mean. This is a general challenge for paradigms based on binary outcomes, where many trials and more complex volatility structures may be needed to sufficiently inform the estimation of parameters at higher levels in the hierarchy"
- "our study examined individuals without a clinical diagnosis who did not suffer from clinically significant delusions but merely exhibited proneness to persecutory ideation"
- "no differences between the volatile phase and the second stable phase were observed. This was because the second stable phase was not long enough for the belief precision to return to the original (prevolatility) values. The second stable phase would have needed to be a lot longer than 42 trials, which would have led to a substantially longer experiment"
- "Hypothesis II, however, has become irrelevant since it was conditional on a specific model emerging as superior from model comparison
- our model selection procedure, however, found a different model to provide the best explanation of the behavioral data"

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: social |
| Algorithmic | general; source+target+context |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params (MEDIUM): Greek symbols had to be reconstructed from mangled (cid:N) glyph codes in the .txt extraction; the mapping (kappa, omega_2, omega_3, mu, zeta, nu, alpha) follows the figure captions and the standard HGF/TAPAS notation used by Diaconescu et al. (2014, 2017), and is consistent throughout the text, but the raw glyphs were not directly readable. The advice-weight parameter appears as one glyph in Table 2/Figure 3 and a different glyph in Equation 8; both are read as zeta.
- all_models_tested n_params (MEDIUM): parameter counts were derived by summing the free perceptual parameters listed in Table 1 plus the response parameters in Table 2 (zeta free only in the integrated family; nu free in all); the paper does not print an explicit n_params column.
- wc_rule3 (MEDIUM): the paper states "both sets of simulations we conducted" and points to online supplemental Figures S2 and S4, but the supplement was not available locally, so it could not be confirmed whether simulation preceded fitting or was only for recovery; scored Partial.
- wc_rule8 (MEDIUM): no posterior predictive check or model validation is described in the main text; the supplement could not be checked, so this may understate the paper.
- wc_rule6 (HIGH): no confusion matrix or model recovery is mentioned anywhere in the main text; scored No per the hard rule, but note the supplement was not accessible.
- sample_size age/sex detail (LOW): not reported in this article; only the inclusion criterion of age 18 or older and a statement that cells were balanced for age, education and sex.
- effect_size (HIGH): the paper genuinely reports only F statistics and p-values for the ANOVAs; no standardized effect sizes exist to extract.
- learning_mode source/target content (MEDIUM): coded as joint because participants learn from both the adviser's action and the outcome, and about both the adviser's hidden intentions and the lottery outcome; the paper does not itself decompose the learning mode this way.

---

Study ID `35f377248165a939d_s1` · [Open this study on the review website](../index.html#paper/diaconescu2020a)
