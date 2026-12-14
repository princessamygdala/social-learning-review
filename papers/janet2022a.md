# Janet et al. (2022)

**Regulation of social hierarchy learning by serotonin transporter availability**

Janet, R., Ligneul, R., Losecaat Vermeer, A. B., Philippe, R., Bellucci, G., Derrington, E., Park, S. Q., & Dreher, J.-C. (2022). Regulation of social hierarchy learning by serotonin transporter availability. Neuropsychopharmacology, 47(13), 2205-2212. https://doi.org/10.1038/s41386-022-01378-2

2022 · peer-reviewed journal · [DOI: 10.1038/s41386-022-01378-2](https://doi.org/10.1038/s41386-022-01378-2)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How is serotonin transporter availability (measured with PET, especially in the dorsal raphe nucleus) related to the brain systems (ventral striatum, amPFC) engaged in learning opponents' social ranks through repeated competitions, and is this relationship specific to social as opposed to non-social learning?

**Study focus (LLM generated):** Social hierarchy learning: how individuals learn the relative dominance status (competitive strength) of three opponents through repeated dyadic competitive interactions, and how that learning and its ventral striatal representation relate to serotonin transporter (SERT) availability in the dorsal raphe nucleus measured with simultaneous PET-fMRI

**Task description:** Participants were led to believe they were competing in real time against three other participants connected online, and on each trial chose which of two displayed opponents to compete against before playing a speeded perceptual decision-making round (judging the majority direction of arrows) against that opponent. Unbeknownst to them, the outcome was predetermined so that each opponent had a fixed probability of the participant winning (28%, 50% or 72%); after a fixation cross participants saw the victory or defeat feedback, and on a small subset of trials rated their confidence in winning against the selected opponent.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other (jointly produced); victory/defeat outcomes of one's own competitive interactions with each opponent |
| Target (learns about) | other; each opponent's relative dominance status (competitive strength), and thereby the group hierarchy |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate on the social prediction error), β (softmax inverse temperature) |
| Y, fit to | choice behavior (which of the two displayed opponents was selected on each trial) |

## Computational level

**Players:** Single agent (participant), multi-target (3 ostensible human opponents forming a fixed three-level dominance hierarchy); each trial is a dyadic competition between the participant and one chosen opponent

**Agent constellation:** Social structure-hierarchy

**Topic (LLM generated):** Groups, identity and social structure; Social exchange; Social hierarchy and status; Competition

**Agent goal:**

- Prediction: Predicting the probability of winning against each opponent, expressed as the opponent's social dominance status value (expected value of social victory) and in periodic confidence ratings about winning against the selected opponent.
- Inference: Inferring each opponent's relative dominance status (competitive strength) and hence the three-level hierarchy from victory/defeat outcomes, updated by a social prediction error.
- Action / policy: Choosing on each trial which of two displayed opponents to compete against (softmax over relative dominance status), with a competitive index quantifying the tendency to challenge the stronger opponent.

**Partner type:** artificial (Participants were led by an elaborate cover story to believe they competed in real time against three other participants connected online; outcomes were in fact predetermined with fixed win probabilities (28%, 50%, 72%) per opponent, and opponent faces came from Todorov's dominance face set.)

**Setting:** lab

**Stimuli:** Faces of three opponents drawn from Todorov's '25 Maximally Distinct Identities, Dominance' set; arrow arrays for the speeded perceptual decision-making competition; binary victory/defeat feedback; visual analogue confidence rating scale

### Main results and effect sizes

- Participants preferred the weaker opponent: main effect of outcome probability on choice frequency (F(2,58) = 42.81) and an outcome probability x task modality interaction (F(2,58) = 8.89); inferior opponent chosen M = 0.40 (SEM 0.02) more than intermediate M = 0.30 (SEM 0.01; t(29) = 3.74) and superior M = 0.29 (SEM 0.02; t(29) = 3.33)
- The winning model was the single-learning-rate Q-learning model with no performance (accuracy) monitoring, exceedance probability 0.99 under BIC and 0.99 under log-likelihood (supplementary Table S5); fitted alpha = 0.39 +/- 0.22 and beta = 3.17 +/- 5.03 in Table S5 (main text reports alpha M = 0.38, SEM = 0.41 and beta M = 2.70, SEM = 0.87)
- Learning rates did not differ between the social and non-social tasks, but the inverse temperature beta was lower in the social task (M = 2.70, SEM = 0.87) than the non-social task (M = 8.01, SEM = 1.39) (Wilcoxon Z(29) = -3.67), interpreted as more exploration in the social context
- SERT availability (BPND of [11C]-DASB) in the dorsal raphe nucleus correlated negatively with the social learning rate (Spearman rho = -0.366); the same correlation was absent in the non-social task (rho = -0.187). Excluding the final 12 trials the social correlation held (one-tailed Pearson r = -0.335)
- Competitive index: main effect of SERT group (low vs high median split) F(1,5) = 4.41, with low-SERT individuals more competitive; in the last trial bin the high-SERT group made fewer competitive choices (median rank 18.87) than the low-SERT group (median rank 12.13; Mann-Whitney Z = -2.09). No main effect of bin (F(1,5) = 0.620) and, in the Results text, no bin x group interaction (F(1,5) = 0.595)
- Whole-brain GLM1: bilateral ventral striatum, anterior mPFC and posterior cingulate/precuneus tracked the updated social dominance status SDS(t+1) (Table S1)
- Whole-brain GLM2 with SDS(t) and SPE(t) as competing non-orthogonalized parametric modulators: bilateral ventral striatum/putamen and anterior mPFC tracked SDS(t); bilateral caudate, anterior mPFC, bilateral superior frontal gyrus, bilateral angular gyrus and middle cingulate tracked SPE(t) (Table S2)
- Ventral striatal BOLD tracking SDS(t) correlated negatively with DRN SERT availability (bilateral r = -0.410; left VS r = -0.383; right VS r = -0.392); no such correlation for SPE(t)-related BOLD
- The social vs non-social difference in these correlation coefficients was significant in both left and right VS (Fisher Z test), establishing specificity to the social task
- Supplement: local VS SERT availability also correlated negatively with VS BOLD tracking SDS(t) (left r = -0.368, right r = -0.401); no correlation with amygdala BPND
- Supplement: DRN SERT availability predicted higher confidence ratings (unstandardized B = 3.196 +/- 1.544, standardized beta = 0.063) in a mixed-effects regression with R-squared = 0.165; and correlated positively with the BAS reward responsiveness subscale (r = 0.427)

**Effect sizes:**

- Correlations (Pearson r / Spearman rho): DRN SERT with social learning rate rho = -0.366; with non-social learning rate rho = -0.187; DRN SERT with bilateral VS BOLD for SDS(t) r = -0.410 (left r = -0.383, right r = -0.392); social learning rate excluding last bin r = -0.335; local VS SERT with VS BOLD for SDS(t) left r = -0.368, right r = -0.401; DRN SERT with BAS reward responsiveness r = 0.427; learning rate vs inverse temperature social rho = -0.393, non-social rho = -0.752. Confidence-rating regression: R-squared = 0.165; standardized betas trial 0.225, reward probability -0.280, previous outcome -0.101, RT_rating 0.084, BPND DRN 0.063 (Table S4). Bayesian model selection exceedance probability 0.99 (BIC) and 0.99 (LL) for the winning social model. NOTE: no Cohen's d, eta-squared or Bayes factors are reported; the behavioral group comparisons are given only as F, t and Z statistics without effect sizes.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (the selected opponent), with the outcome jointly produced by the participant and that opponent in a head-to-head competition -> **joint** [social] |
| Source content | outcome (binary social victory / social defeat in the perceptual competition; coded R = 1 for a victory, 0 for a defeat) -> **joint** [social] |
| Target type | other (each of the three opponents individually; across the three opponents this amounts to learning a social structure, the dominance hierarchy) [social] |
| Target content | state (the opponent's social dominance status / competitive strength, a stable trait-like attribute of the opponent). Note that in the model this target is formally an expected value of winning against that opponent, SDS_i, which the authors interpret as the opponent's dominance status. [social] |

## Algorithmic level

**Winning model:** Single-learning-rate Q-learning (delta rule) on the opponent's social dominance status with softmax choice and no performance/accuracy monitoring. p(i) = exp(beta*SDS_i) / [exp(beta*SDS_i) + exp(beta*SDS_j)]; SDS_i(t+1) = SDS_i(t) + alpha*(R(t) - SDS_i(t)) = SDS_i(t) + alpha*SPE(t), with R = 1 for a victory and 0 for a defeat. Fitted alpha = 0.39 +/- 0.22, beta = 3.17 +/- 5.03 (Table S5). IMPORTANT LABELLING CONFLICT: the main text calls this winning model 'RL1', while supplementary Table S5 assigns the winning row (BIC sum -3232, exceedance probability 0.99) to the model it labels 'RL3 (1 alpha - no error update)' and describes 'RL1' as '1 alpha - error update'. The identity of the winning model as one learning rate with no accuracy monitoring is stated consistently in the main text, in the supplement and in the Fig. S6 caption; only the RL number is inconsistent.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / Q-learning delta-rule value updating with softmax action selection

**Class:** prediction error learning (here a social prediction error over competitive victories and defeats), with the learned value read out as the opponent's dominance status

**MB / MF / Bayesian:** MF (model-free Q-learning / delta rule)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha [S] — learning rate applied to the social prediction error from victories and defeats, constrained to [0,1], fitted mean 0.39 +/- 0.22 (Table S5; main text reports M = 0.38, SEM = 0.41); beta — softmax inverse temperature over the difference in opponents' social dominance status, constrained positive, fitted mean 3.17 +/- 5.03 (Table S5; main text reports M = 2.70, SEM = 0.87). Parameters present only in the non-winning models: alpha_win and alpha_loss [S] (asymmetric learning rates for victories vs defeats, RL4-RL6) and omega (performance-weighting parameter scaling the update by the participant's own normalized reaction-time performance, RL2 and RL5).

**Update rule (LLM generated):**

$$
SDS_i(t+1) = SDS_i(t) + \alpha (R(t) - SDS_i(t))
$$

**Social term (LLM generated):**

```text
No separate social parameter: the learned value SDS_i(t) is the opponent's social dominance status and SPE(t) = R(t) − SDS_i(t) with R(t) = 1 for a victory and 0 for a defeat over that opponent (Supplementary Eq. 2-3); the same two-parameter model is fitted to the non-social slot-machine task with Q(t) in place of SDS(t)
```

**Social parameter(s):** No parameter is formally social-specific in its mathematical form; the winning model has the same two parameters as the non-social control model. What makes alpha social here is its argument: alpha scales the social prediction error SPE(t), the difference between the social outcome (victory = 1, defeat = 0) and the current social dominance status of the opponent, and it is this alpha that correlates negatively with DRN SERT availability in the social task but not in the non-social task. The social latent quantity is SDS_i(t), the opponent's social dominance status, which is a model variable and not a free parameter.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| RL1 (Table S5: '1 alpha - error update') | Q-learning delta rule, softmax | 2 | BIC sum -3259; LL sum -2958; alpha 0.37 +/- 0.21; beta 3.15 +/- 5.42 |
| RL2 (Table S5: '1 alpha - 1 omega - error update') | Q-learning delta rule with performance weighting, softmax | 3 | BIC sum -3345; LL sum -2996; alpha 0.37 +/- 0.19; beta 2.60 +/- 4.64; omega 0.6 +/- 0.19 |
| RL3 (Table S5: '1 alpha - no error update') | Q-learning delta rule, softmax | 2 | BIC sum -3232; LL sum -2931; alpha 0.39 +/- 0.22; beta 3.17 +/- 5.03; exceedance probability 0.99 (BIC) and 0.99 (LL) — WINNING MODEL |
| RL4 (Table S5: '2 alpha - error update') | Q-learning with asymmetric (victory/defeat) learning rates, softmax | 3 | BIC sum -3300; LL sum -2951; alpha_win 0.39 +/- 0.21; alpha_loss 0.35 +/- 0.24; beta 3.29 +/- 5.48 |
| RL5 (Table S5: '2 alpha - 1 omega - error update') | Q-learning with asymmetric learning rates and performance weighting, softmax | 4 | BIC sum -3393; LL sum -2996; alpha_win 0.39 +/- 0.19; alpha_loss 0.36 +/- 0.22; beta 2.85 +/- 5.02; omega 0.65 +/- 0.18 |
| RL6 (Table S5: '2 alpha - no error update') | Q-learning with asymmetric learning rates, softmax | 3 | BIC sum -3284; LL sum -2936; alpha_win 0.38 +/- 0.21; alpha_loss 0.41 +/- 0.25; beta 3.68 +/- 5.5 |

**Comparison metric:** Random-effects Bayesian model selection implemented in the VBA toolbox (Daunizeau et al., 2014), using both the Bayesian information criterion (BIC) and the log-likelihood (LL) as the comparison metric, summarized as estimated model frequencies and exceedance probabilities (Table S5, Fig. S6). The authors state that the model with the highest exceedance probability under BIC was the one analyzed.

**Fitting method:** individual-level-fit (subject-level estimation of optimal parameters and goodness of fit using the Variational Bayes Approach implemented in the VBA MATLAB toolbox)

**Fitted data:** choice behavior (which of the two displayed opponents was selected on each trial)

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
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors: SDS(t+1) in GLM1; SDS(t) and SPE(t) as competing, non-orthogonalized parametric modulators of the outcome onset in GLM2), combined with simultaneous [11C]-DASB PET quantification of SERT binding potential (SRTM kinetic modeling, cerebellar grey matter reference) and ROI-level BOLD-PET correlation analyses

**Analysis type:** both (whole-brain cluster-level FWE-corrected GLMs for all reported contrasts, plus anatomically defined ROIs — bilateral nucleus accumbens/ventral striatum, anterior mPFC and dorsal raphe nucleus from the AAL3 atlas — used with MarsBaR to extract BOLD and PET BPND values for the between-subject correlations)

**Contrasts:**

- SDS(t+1) parametric modulation at outcome, GLM1 (bilateral ventral striatum, anterior mPFC, posterior cingulate/precuneus, dlPFC, angular gyrus, cerebellum)
- SDS(t) parametric modulation at outcome, GLM2 (bilateral ventral striatum/putamen, anterior mPFC, right middle temporal gyrus)
- SPE(t) parametric modulation at outcome, GLM2 (bilateral caudate, anterior mPFC, bilateral superior frontal gyrus, bilateral angular gyrus, left middle cingulate, lingual gyrus)
- Between-subject correlation of ROI BOLD for SDS(t) with DRN [11C]-DASB BPND (bilateral VS r = -0.410
- left r = -0.383
- right r = -0.392)
- Between-subject correlation of ROI BOLD for SPE(t) with DRN BPND (not significant)
- Social > non-social comparison, GLM5, contrast [1/2 -1 1/2] (greater SDS(t) than Q(t) signal in right middle temporal gyrus, bilateral middle frontal gyrus, right superior parietal lobule, right caudate, right inferior frontal gyrus
- greater SPE(t) than PE(t) signal in putamen)

**Key regions:** Bilateral ventral striatum and anterior medial prefrontal cortex track the opponent's social dominance status at the outcome of the competition; bilateral caudate, anterior mPFC, superior frontal gyrus and angular gyrus track the social prediction error; ventral striatal encoding of dominance status is the signal that scales inversely with dorsal raphe nucleus SERT availability.

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, vmPFC, dlPFC, PCC/precuneus, TPJ, STS

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Ventral striatum R | 14 | 14 | -8 |
| Ventral striatum L | -18 | 14 | -9 |
| Anterior mPFC L | -4 | 57 | -4 |
| dlPFC R | 50 | 32 | 18 |
| Anterior cingulate cortex | -15 | -46 | 38 |
| Posterior cingulate cortex / precuneus | 6 | -46 | 48 |
| Inferior temporal gyrus | -57 | -56 | -6 |
| Angular gyrus R | 40 | -72 | 46 |
| Cerebellum | 36 | -74 | -38 |
| Putamen L | -16 | 14 | -6 |
| Putamen R | 16 | 14 | -2 |
| Anterior mPFC | -4 | 52 | -3 |
| Middle temporal gyrus R | 57 | -58 | 2 |
| Caudate R | 10 | 18 | 8 |
| Caudate L | -9 | 14 | 2 |
| Anterior mPFC | 4 | 62 | 3 |
| Superior frontal gyrus R | 27 | 18 | 51 |
| Superior frontal gyrus L | -21 | 21 | 54 |
| Middle cingulate gyrus L | -3 | -39 | 33 |
| Angular gyrus R | 40 | -60 | 28 |
| Angular gyrus L | -44 | -66 | 45 |
| Inferior temporal gyrus L | -46 | -51 | -18 |
| Lingual gyrus R | 12 | -81 | -9 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** Simultaneous PET-fMRI (model-based fMRI with [11C]-DASB PET for SERT binding potential) plus behavioral measures and personality questionnaires

**Population:** Healthy adult community/university volunteers, males only (Mean 23.4 years (SD 2.9); supplementary Table S6 gives mean 23.5, range 19-32)

**Sample size:** N = 30 analyzed (32 recruited; 1 excluded for expressing serious doubts about the cover story, 1 for a technical PET problem). All male university students; mean age 23.4 years, SD 2.9 (supplementary Table S6: mean 23.5, range 19-32). Median split on DRN SERT availability produced two groups of 15.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (no preregistration is mentioned in the main text or supplement; ethics approval is reported as CPP Sud-Est IV, ID RCB 2016-A01588-43)

**Code / repository:** not reported

**Limitations (from the paper):**

- Although we considered that each opponent's profile was of a fixed strength over the course of the experiment (one stronger, one equal and one weaker), in real life situations social hierarchy can be unstable and interact with the current status as well as with stress
- we acknowledge that winning and losing, and the neurobiological processes involved in such a context, might be different from winning and losing in an established social dominance hierarchy
- changes in volatility of the dominance profile might change the learning rate dynamics
- dyadic social competitive interactions are not the only way to access the highest rank within a group of individuals, since social hierarchy can also be learned by observation of others' interactions without participating in these interactions directly and complex collective dynamics can participate in their stabilization or destabilization through the formation of coalitions
- our sample size is relatively small (n = 30) which may limit its sensitivity to weaker statistical associations between 5-HT and behavior
- because our results are correlational, neuropharmacological studies will be needed to determine causal links between serotonin manipulation and BOLD signal in the context of learning hierarchies
- the results are valid only for the healthy male population, and generalization of these results in a female sample is something that needs to be done
- one must be cautious when interpreting the results produced by [11C]-DASB, since this tracer only marks the level of the free serotonin reuptake transporter (supplement)
- in humans, methods such as PET or pharmacological approaches are on the timescale of minutes and cannot resolve the sub-second computations supported by fast neuromodulation (supplement)

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- winning_model: MEDIUM — the model's mathematical form and its identity as 'one learning rate, no accuracy monitoring' are stated directly and consistently, but the RL number conflicts between the main text (RL1) and Table S5 (RL3), so the label alone is unreliable. model_params fitted values: MEDIUM — the main text and Table S5 give different means and dispersions for the same parameters, and the table does not state whether the +/- values are SD or SEM. all_models_tested n_params: MEDIUM — the n-parameter column of Table S5 as extracted from the supplementary PDF prints 1 for RL3 and 2 for RL6, which contradicts the number of free parameters implied by the model equations; the values entered here are derived from the equations, not read cleanly from the table. all_models_tested BIC/LL values: MEDIUM — Table S5 is heavily reflowed in the PDF text layer and the digits were reassembled by column position. coordinates_peak: MEDIUM — coordinates are read directly from supplementary Tables S1-S3, but hemisphere labels are inconsistent in the source (some peaks carry no L/R tag) and the 'anterior cingulate cortex' label at -15, -46, 38 is anatomically implausible. wc_rule2: MEDIUM — six models were compared, but they are all variants of one Q-learning scheme, so competing hypotheses are represented narrowly. wc_rule8: MEDIUM — Fig. 2B plots observed against model-predicted choice frequencies, which is a graphical posterior predictive check, but no quantitative validation statistic is given. wc_rule10: MEDIUM — scored No because no data or code availability statement was found anywhere in the article or supplement; this is an absence of evidence rather than an explicit refusal to share. effect_size: HIGH for the correlations and regression betas, but note that no standardized effect sizes accompany the ANOVA and t-test results.

---

Study ID `f6622fd23ea2470b0_s1` · [Open this study on the review website](../index.html#paper/janet2022a)
