# Sladky et al. (2026)

**Age and loneliness relate to reduced trust learning and alterations in amygdala function**

Sladky, R., Riva, F., & Lamm, C. (2026). Age and loneliness relate to reduced trust learning and alterations in amygdala function. iScience, 29, 116747. https://doi.org/10.1016/j.isci.2026.116747

2026 · peer-reviewed journal · [DOI: 10.1016/j.isci.2026.116747](https://doi.org/10.1016/j.isci.2026.116747)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI · neural, Older adults or lifespan, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How aging and loneliness relate to trust learning at the behavioral (investments), computational (learning rate, volatility and prior-belief parameters) and neural (amygdala and dopaminergic midbrain) levels when people repeatedly interact with a trustworthy and an untrustworthy trustee.

**Study focus (LLM generated):** trust learning; effects of aging and loneliness on trust learning (behavioral, computational and amygdala/dopaminergic-midbrain level)

**Task description:** Participants played the investor in a repeated trust game inside the MRI scanner against two ostensibly human, age- and gender-matched trustees (confederates met before the session), 20 rounds with each trustee in alternating order; each round they invested 1-10 of 10 points, the investment was tripled, and the trustee returned a share. One trustee's preprogrammed schedule returned at least the investment (trustworthy) and the other returned at most the investment (untrustworthy); points were converted to Euros, and trustworthiness ratings were collected after the game.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (trustee); monetary back-transfer outcomes relative to investment |
| Target (learns about) | other (trustee); trustworthiness belief (latent trait/state) and its volatility |
| f, model | hierarchical Gaussian filter |
| θ, parameters | mu0 (initial trust), omega_trustworthy, omega_untrustworthy, γ (choice uncertainty), η (slope) |
| Y, fit to | choice behavior (trial-by-trial investments, 1-10 points) |

## Computational level

**Players:** Single agent (participant as investor), two dyadic partners (one trustworthy and one untrustworthy trustee, confederates with preprogrammed back-transfers)

**Agent constellation:** Dyadic-interactive

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Modulators and contexts of learning; Uncertainty and change; Trust and trustworthiness; Reciprocity; Social exclusion and isolation; Uncertainty and change

**Agent goal:**

- Prediction: Predicting the back-transfer each trustee will return on the current round (trust prediction error when returns exceed or fall short of expectation).
- Inference: Inferring each trustee's latent trustworthiness (trial-by-trial belief mean and precision) and how volatile that trustworthiness is (omega per trustee).

**Partner type:** artificial (Two age- and gender-matched confederates were introduced in person as the trustees, but back-transfers followed preprogrammed schedules (trustworthy returns at least the investment; untrustworthy at most the investment); credibility of the confederates was verified afterwards.)

**Setting:** lab

**Stimuli:** photographs of the two trustees' faces, numeric investment choices, monetary back-transfer feedback (points converted to Euros)

### Main results and effect sizes

- Older adults invested less overall than younger adults (std. beta = 0.52) and less in the first round (initial trust, std. beta = 0.58); lonely groups invested less (std. beta = -0.40) and especially in the untrustworthy trustee (std. beta = -1.13); age x loneliness x trustee interaction (beta = -32.42), with the age effect on trustworthy-trustee investment amplified by loneliness (OL+ vs YL- difference = -42.80 points)
- Investment difference between trustees (learning index) was larger in younger adults (eta-squared partial = 0.25) with an age x loneliness interaction (eta-squared partial = 0.05); last-round difference larger in younger adults (eta-squared partial = 0.12); reciprocal investments more frequent in younger adults (eta-squared partial = 0.14); investment change across rounds larger in older adults (eta-squared partial = 0.10) with an age x loneliness interaction (eta-squared partial = 0.04)
- HGF parameters: initial trust mu0 lower in older adults (eta-squared partial = 0.97) and in lonely participants (eta-squared partial = 0.38); choice precision gamma lower in older adults (eta-squared partial = 0.08); learning rate (precision weight) psi lower in older adults (eta-squared partial = 0.23), lower with loneliness (eta-squared partial = 0.04) and age x loneliness interaction (eta-squared partial = 0.10) with psi lowest in lonely older adults; belief volatility omega (mean, trustworthy, untrustworthy) lower in older adults (eta-squared partial = 0.28, 0.44, 0.15), with loneliness and interaction effects for mean and trustworthy-trustee omega
- Trial-by-trial psi was higher for the untrustworthy trustee and in learners (LRN+), and higher in younger than older lonely learners
- Preparation phase: amygdala BLA (eta-squared partial = 0.05), CeA (0.07) and BST (0.08), NAc (0.14), basal forebrain (0.06) and SN+VTA (0.13) activation lower in older adults; outcome phase: BLA (0.09), CeA (0.09), NAc (0.06) and basal forebrain (0.09) activation higher in older adults, SN+VTA lower in older adults (0.04) with age x loneliness interaction (0.06; lonely older adults lowest)
- Outcome-phase activation in BLA, BST and NAc was negatively related to trial-wise psi; coupling between psi and BLA was higher in younger adults and in non-lonely older adults; coupling between SN+VTA and BLA/BST/NAc was positive but lower in older adults and, for BLA, lowest in lonely older adults
- Whole-brain: age-related lower activity in anterior insula and posterior hippocampus (preparation) and posterior hippocampus (outcome) at p < 0.05 FWE; no loneliness or interaction effects at strict thresholds

**Effect sizes:**

- Standardized betas from LMMs (total investment age: 0.52; loneliness: -0.40; loneliness x untrustworthy trustee: -1.13; initial investment age: 0.58; trustee x round: -0.37); partial eta-squared from ANOVAs (behavioral 0.04-0.25; HGF parameters mu0 0.97 and 0.38, gamma 0.08, psi 0.23/0.04/0.10, omega 0.15-0.54; VOI activation 0.03-0.14); coupling analyses reported as t statistics and p values only

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (trustee; two trustees, one trustworthy, one untrustworthy); Source content (social): outcome (back-transfer relative to the amount invested) [social] |
| Source content | outcome (back-transfer relative to the amount invested) [social] |
| Target type | other (trustee); Target content (social): state (mental state; belief about the trustee's trustworthiness, tracked as a Gaussian belief with volatility) [social] |
| Target content | state (mental state; belief about the trustee's trustworthiness, tracked as a Gaussian belief with volatility) [social] |

## Algorithmic level

**Winning model:** Hierarchical Gaussian filter for trustworthiness beliefs (Gaussian random walk, per-trustee belief volatility omega, precision weight psi as dynamic learning rate, initial belief mu0) with ordinal logistic response model (choice uncertainty gamma, slope eta); identical to the model of Mikus et al. (2023)

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** Hierarchical Gaussian Filter (Bayesian belief updating)

**Class:** precision-weighted prediction error learning of trustworthiness beliefs with volatility tracking; ordinal logistic choice mapping

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- mu0 = initial trustworthiness belief (initial trust) [S]; omega_trustworthy and omega_untrustworthy = belief volatility per trustee (step size of the Gaussian random walk) [S]; psi_t = precision weight, trial-wise dynamic learning rate on the trustworthiness prediction error (derived quantity, not a free parameter) [S]; gamma = choice uncertainty/precision of the ordinal logistic link; eta = slope of the ordinal logistic link. Mean fitted values are not reported numerically (shown only in Figure 2B); group differences are reported as F statistics and partial eta-squared.

**Social parameter(s):** omega (belief volatility about each trustee's trustworthiness, separate for trustworthy and untrustworthy trustee) and psi (precision weight, the trial-wise learning rate on the trustworthiness prediction error); mu0 (initial trust in an unknown trustee)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| HGF with per-trustee volatility and ordinal logistic link (winning; Mikus et al., 2023 model) | Hierarchical Gaussian Filter | mu0, omega_trustworthy, omega_untrustworthy, gamma, eta per participant (5 subject-level; group-level hyperparameters estimated jointly) | not stated in this paper |
| alternative HGF versions and Rescorla-Wagner models (not specified in this paper; comparison reported in Mikus et al., 2023 and stated to be re-verified in the present sample) | HGF variants; Rescorla-Wagner | not stated | not stated |

**Comparison metric:** not stated; paper says the winning model 'remained the same in the present sample' using model comparison but names no metric and reports no values (original comparison in Mikus et al., 2023)

**Fitting method:** individual-level-fit within a hierarchical Bayesian model (individual and group-level parameters estimated in one inferential step; 2 x 2 group design)

**Fitted data:** choice behavior (trial-by-trial investments, 1-10 points)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** univariate GLM (8 regressors: 4 task phases x 2 trustees) with anatomical volume-of-interest analyses; whole-brain group contrasts; post hoc LMMs relating trial-wise VOI BOLD in the outcome phase to the model-derived learning rate psi and to SN+VTA activity (no parametric model-based regressor in the first-level GLM)

**Analysis type:** both

**Contrasts:**

- Older vs younger adults (and age x loneliness) in preparation-phase VOI activation: BLA, CeA, BST, NAc, BF, SN+VTA all Y > O
- Older vs younger adults in outcome-phase VOI activation: BLA, CeA, NAc, BF O > Y
- SN+VTA Y > O with age x loneliness interaction (OL- > OL+)
- Whole-brain older > younger and younger > older, preparation and outcome phases (p < 0.05 FWE
- Figure S1)
- Trial-wise VOI BOLD (outcome) ~ psi: negative in BLA, BST, NAc
- psi x SN+VTA x group coupling in BLA lower in older and in lonely older adults

**Key regions:** Basolateral amygdala, central amygdala, bed nucleus of the stria terminalis, nucleus accumbens, basal forebrain and SN/VTA: lower in older adults during trust decision preparation, higher (except SN/VTA) in older adults at outcome; BLA and NAc outcome activity coupled to the HGF learning rate and to SN/VTA, with weaker coupling in older and lonely older adults; whole-brain age effects in anterior insula and posterior hippocampus.

### Peak coordinates (MNI)

unavailable — not in main text or supplement

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T, multiband EPI) with behavioral task and computational modeling

**Population:** healthy adults; older adults (64-84) versus younger adults (20-33), preselected for high versus low self-reported loneliness (20-33 years (younger, n = 62; means 23.6-24.0) and 64-84 years (older, n = 52; means 70.0-70.9))

**Sample size:** N=114 (52 older adults, 64-84 years, 29 f/23 m: 25 low-loneliness, 27 high-loneliness; 62 younger adults, 20-33 years, 31 f/31 m: 31 low-loneliness, 31 high-loneliness); trustworthiness ratings missing for 7 older adults

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- our cross-sectional study design cannot discriminate between aging and cohort effects or account for individual trajectories
- the evidence we provide is correlational in nature (SN + VTA BOLD response, no experimental manipulation of dopamine) and is based on indirect evidence of dopaminergic function (no measure of explicit dopamine availability)
- there are translational differences between rodent social isolation models and the subjective experience of loneliness in humans
- a key methodological challenge is potential age-related differences in the BOLD response
- our participant sample was unbalanced by education level
- the age loneliness interaction effect did not remain statistically significant for the total investment differences, CeA outcome and SN + VTA outcome when using UCLA loneliness scores as a continuous variable
- older participants showed lower initial trust, and this may have affected subsequent learning rates
- we did not directly measure domain-general differences in risk sensitivity and exploration-exploitation tendencies and thus cannot rule out that they (partially or fully) affected task performance
- our task design may not be sensitive enough to distinguish alternative explanations of the activation dynamics across task phases, which should be considered exploratory

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target+context |
| Neural | shared |

## Fields flagged low or medium confidence

- all_models_tested (MEDIUM: alternative models are described only as 'different versions of the HGF and Rescorla-Wagner models' with reference to Mikus et al., 2023; none listed here); model_comparison_metric (LOW: not stated); model_params (MEDIUM: parameter roles are stated but no fitted means and no equations are given in the main text or supplement; the paper refers to Mathys et al. and Mikus et al. and to shared R code); n_params (MEDIUM: five subject-level parameters inferred from the description, not stated as a count); fmri_model_type (MEDIUM: composite description; no parametric model-based regressor was used, psi was related to extracted VOI time series post hoc); analysis_type (HIGH: whole-brain in Figure S1 plus anatomical VOIs); wc_rule7 (MEDIUM: comparison claimed, nothing shown; scored Partial per the contract exception); effect_size (HIGH for the values listed; coupling analyses have no effect sizes)

---

Study ID `ec721bb541b821be6_s1` · [Open this study on the review website](../index.html#paper/sladky2026a)
