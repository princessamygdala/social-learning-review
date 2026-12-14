# Ligneul et al. (2016), Study 1 of 2

**Dynamical representation of dominance relationships in the human rostromedial prefrontal cortex**

Ligneul, R., Obeso, I., Ruff, C. C., & Dreher, J.-C. (2016). Dynamical representation of dominance relationships in the human rostromedial prefrontal cortex. Current Biology, 26(23), 3107-3115. https://doi.org/10.1016/j.cub.2016.09.015

2016 · peer-reviewed journal · [DOI: 10.1016/j.cub.2016.09.015](https://doi.org/10.1016/j.cub.2016.09.015)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](ligneul2016b.md)

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How the human brain learns the dominance status of specific opponents from competitive victories and defeats and adjusts behavior accordingly during dynamic social interactions, specifically whether the rmPFC tracks and updates social dominance status and competitive prediction errors.

**Study focus (LLM generated):** Social dominance / social hierarchy learning: how the brain learns and dynamically updates the dominance status of specific opponents from the sequence of competitive victories and defeats experienced against them, in the absence of external monetary incentives.

**Task description:** Participants performed a perceptual decision task (judging whether the majority of 46 stationary arrows pointed left or right) framed as an online, real-time competitive game against three other players who were implicitly associated with 33%, 50% and 66% win frequencies; the participant was told the faster accurate responder wins. In 15-trial mini-blocks against the same opponent (plus a non-competitive control condition in which the participant simply had to press the same button as a fourth player), competitive victories and defeats were covertly controlled by the computer so that an implicit skill-based dominance hierarchy emerged.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other/joint; the win-or-lose outcome of each head-to-head competition against a specific opponent (plus jointly produced success/failure in the non-competitive control condition). |
| Target (learns about) | Other/dyad; each opponent's social dominance status (SDS_i), i.e. the anticipated probability of prevailing over that specific individual. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | none fitted (learning rate α fixed a priori at 0.1; no choice rule because participants made no choices between opponents in experiment 1) |
| Y, fit to | Neural activity. The RL algorithm was applied to the computer-delivered sequence of competitive outcomes and its trial-by-trial variables (SDS_i, cPE, ncPE) were regressed on BOLD signal (GLM1/GLM3). It was not fit to behavior: participants made no competitive choices in the scanner, and learning was verified separately in post-scan tests. |

## Computational level

**Players:** Single agent (participant), multi-target (3 ostensible opponents in the competitive condition plus 1 partner in the non-competitive coordination condition); interactions were dyadic on any given trial; opponents were presented as real humans playing online in real time but outcomes were covertly scripted.

**Agent constellation:** Group

**Topic (LLM generated):** Groups, identity and social structure; Social exchange; Mentalizing and social inference; Social hierarchy and status; Competition; Competence and reliability as attributes

**Agent goal:**

- Prediction: Predicting the probability of prevailing over each specific opponent (SDS_i), updated by a competitive prediction error after each victory or defeat and regressed on rmPFC BOLD.
- Inference: Inferring each opponent's rank in the implicit skill hierarchy (inferior, intermediate, superior) from the history of competitive outcomes, tested by post-scan recall and avoidance tasks.
- Evaluation: Affective appraisal of competitive victories versus defeats relative to matched non-competitive successes and failures, encoded in ventral striatum, vmPFC and amygdala independently of learning.

**Partner type:** artificial (Three opponents and one coordination partner shown by face photographs and described as other individuals playing online in real time; victories and defeats were in fact covertly controlled by the computer to produce 33%, 50% and 66% win rates.)

**Setting:** lab

**Stimuli:** Face photographs of the three opponents and of the control player (shown before each mini-block and at each outcome); arrays of 46 stationary arrows for the competitive perceptual judgment; horizontal bars (no perceptual judgment) in the non-competitive coordination condition; win/lose (and shared success/failure) feedback.

### Main results and effect sizes

- Participants learned the implicit ranks of the opponents from competitive feedback, verified in two post-scan incentivized tests (certainty-equivalence and incentive-choice tests; Figure 2A). Effect sizes not reported for these tests.
- The rmPFC (MNI [6, 59, 10]) was the only brain region encoding both positive and negative competitive prediction errors (cPEs) at whole-brain cluster-corrected thresholds; the signal was signed, being more positive for larger positive cPEs (victories against opponents predicted to be superior) and more negative for larger negative cPEs (defeats against opponents predicted to be inferior).
- The rmPFC also encoded the anticipated social dominance status SDS_i at the decision stage (ROI analysis inside the cPE conjunction cluster: t(1,27) = 3.8); a similar SDS_i representation was reported in right dorsolateral PFC (Table S1, not accessible).
- rmPFC activity was not explained by outcome valence, opponent identity or their interaction (GLM2/GLM3), and showed no significant encoding of non-competitive prediction errors (ncPEs; t(1,27) = 0.32).
- cPE and ncPE signals in rmPFC were uncorrelated (r = 0.09), arguing against a domain-general reward prediction error.
- A whole-brain outcome-valence x task-type (compete/coordinate) interaction was significant in bilateral ventral striatum (MNI [-15, 17, -2]), vmPFC (MNI [-3, 47, -11]) and, with small-volume correction, bilateral amygdala (MNI [-24, -19, -17] and [21, -7, -26]) and midbrain (MNI [6, -13, -11]). Social defeats de-activated ventral striatum, amygdala and midbrain more than control failures; vmPFC was the only region with increased BOLD to competitive victories versus control successes.
- Striatal sensitivity to competitive outcomes correlated with the behavioral inhibition (BIS-BAS) scale (Figure S5D; correlation value not given in the main text).
- Reaction times decreased significantly after a defeat while accuracy was unchanged (Figure S4; statistics reported in the supplement, not accessible).

**Effect sizes:**

- The paper reports test statistics and p-values rather than standardized effect sizes for its main neural results. Correlations reported in the main text for experiment 1: rmPFC cPE-ncPE correlation r = 0.09 (non-significant). All other experiment-1 results are reported as t statistics (t(1,27) = 3.8 for SDS_i encoding; t(1,27) = 0.32 for ncPE encoding). No Cohen's d, eta-squared, R-squared, Bayes factors or odds ratios are given for this experiment.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (each of three opponents), jointly with self -> **joint** (the win/loss outcome is produced by the participant and the opponent together) [social] |
| Source content | outcome (competitive victory / defeat) -> **joint** [social] |
| Target type | other (each specific opponent i), and by implication the self-other dyad -> **joint** (the paper stresses that social dominance status indexes 'the status of an inter-personal relationship' and must be 'common to both members of a dyad') [social] |
| Target content | state (relational state; the opponent's social dominance status SDS_i, i.e. the anticipated probability of prevailing over that individual) -> **joint** [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner delta rule on opponent-specific social dominance status, single learning rate FIXED a priori at alpha = 0.1 (not fitted): SDS_i(t+1) = SDS_i(t) + alpha * (R - SDS_i(t)), with R = 1 for victory, 0 for defeat (0.5 for evens in the general formulation). No competing model was tested and no model comparison was performed in experiment 1.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule value updating)

**Class:** Prediction error learning (trial-by-trial updating of a relational value used as a model-based fMRI regressor)

**MB / MF / Bayesian:** MF (model-free delta-rule value updating)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha = 0.1 [S] (learning rate governing the update of the opponent-specific social dominance status; FIXED a priori, not estimated from data). No inverse temperature was used in experiment 1 because participants made no choices between opponents in the scanner. Derived trial-by-trial quantities used as fMRI regressors: SDS_i (social dominance status of the current opponent, at the perceptual decision stage), cPE (competitive prediction error, at the outcome stage) and ncPE (non-competitive prediction error, control condition).

**Update rule (LLM generated):**

$$
SDS_i(t+1) = SDS_i(t) + \alpha \cdot (R - SDS_i(t))
$$

**Social term (LLM generated):**

$$
SDS_i(t+1) = SDS_i(t) + \alpha \cdot (R - SDS_i(t))
$$

**Social parameter(s):** SDS_i (social dominance status): an opponent-specific, dyadic value representing the anticipated probability of prevailing over individual i, updated by alpha. cPE (competitive prediction error): the signed discrepancy between the competitive outcome and the prior SDS_i, which the authors argue is a socially specific teaching signal distinct from a domain-general reward prediction error (its non-social counterpart, ncPE, was estimated in the coordination control condition).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Rescorla-Wagner update of opponent-specific social dominance status (SDS_i), single learning rate fixed at 0.1 | Rescorla-Wagner | 1 | none - no model comparison was performed in experiment 1; the learning rate was set a priori rather than estimated |

**Comparison metric:** None. No model comparison metric was applied in experiment 1; the single Rescorla-Wagner rule was imposed with a fixed learning rate. Model comparison (Bayesian group comparison, exceedance probability) was performed only in experiment 2.

**Fitting method:** params-calculated-independently (learning rate fixed a priori at 0.1; no parameter estimation, no individual- or group-level fitting for experiment 1)

**Fitted data:** Neural activity. The RL algorithm was applied to the computer-delivered sequence of competitive outcomes and its trial-by-trial variables (SDS_i, cPE, ncPE) were regressed on BOLD signal (GLM1/GLM3). It was not fit to behavior: participants made no competitive choices in the scanner, and learning was verified separately in post-scan tests.

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) for GLM1/GLM3, plus categorical univariate GLM (GLM2) and ROI analyses

**Analysis type:** both (whole-brain FWE cluster-corrected analyses, plus ROI analyses within the rmPFC cPE conjunction cluster and small-volume correction for amygdala and midbrain)

**Contrasts:**

- Positive cPE (parametric, outcome stage) > baseline: rmPFC, frontoparietal network, bilateral anterior insula, right medial temporal lobe (whole-brain, p < 0.05 FWE cluster-corrected, cluster-forming p < 0.001)
- Negative cPE (parametric, outcome stage) > baseline: rmPFC, posterior cingulate cortex
- Conjunction positive cPE AND negative cPE: right bank of medial rmPFC (MNI [6, 59, 10]) - the only region encoding cPEs of both valences
- SDS_i (parametric, perceptual decision stage): rmPFC ROI within the cPE conjunction cluster (t(1,27) = 3.8)
- also right dorsolateral PFC (Table S1, not accessible)
- ncPE (non-competitive prediction error, control condition): no significant rmPFC effect (t(1,27) = 0.32)
- [win against superior/inferior] > [lose against inferior/superior] and the reverse (GLM2): no significant rmPFC effect
- Interaction 'competitive victory and control failure > competitive defeat and control success' (GLM2, matched 50% conditions): bilateral ventral striatum, vmPFC (whole-brain, p < 0.05 FWE cluster-corrected)
- bilateral amygdala (SVC, 8 mm sphere) and midbrain (SVC within brainstem mask)
- Effect sizes for these contrasts are not reported
- the paper gives t values and corrected p thresholds only.

**Key regions:** Competitive prediction errors of both valences in rostromedial PFC (BA10); anticipated opponent dominance status (SDS_i) also in rmPFC at the decision stage and in right dorsolateral PFC; negative cPE additionally in posterior cingulate; positive cPE additionally in a frontoparietal network, bilateral anterior insula and right medial temporal lobe; learning-independent affective responses to competitive victories in vmPFC and to defeats (de-activation) in ventral striatum, amygdala and midbrain.

**Regions, atlas parcels of the reported peaks (LLM generated):** dmPFC, vmPFC, striatum, hippocampus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| rmPFC (conjunction of positive and negative competitive prediction error) | 6 | 59 | 10 |
| rmPFC, social dominance status (SDS_i) at decision stage, as printed in the paper | 48 | 8 | 25 |
| Bilateral ventral striatum (competitive vs control outcome-valence interaction) | -15 | 17 | -2 |
| vmPFC (competitive vs control outcome-valence interaction) | -3 | 47 | -11 |
| Left amygdala (SVC, 8 mm sphere) | -24 | -19 | -17 |
| Right amygdala (SVC, 8 mm sphere) | 21 | -7 | -26 |
| Midbrain (SVC within brainstem mask) | 6 | -13 | -11 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (model-based fMRI with parametric regressors; SPM8)

**Population:** Healthy adults (all male); right-handed, no history of psychiatric or neurologic disorder, Caucasian ethnicity per stated inclusion criteria. (18-27 years (mean 22 years))

**Sample size:** N = 28 men (mean age 22 years, range 18-27 years); all right-handed, no history of psychiatric or neurologic disorder, Caucasian ethnicity per the stated inclusion criteria. Degrees of freedom in the reported t tests (t(1,27)) are consistent with 28 participants.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The article has no dedicated limitations section. The Discussion notes: 'neuroimaging studies have also highlighted the importance of other brain regions in the appraisal of social rank'
- 'The amygdala has also been highlighted as a key structure for learning social hierarchies by observation [24] rather than by direct competition (as in the current experiments)'
- 'Although we found no learning-related signals in the ventral striatum or amygdala, these two regions differentiated social victories and defeats'
- 'This correlation suggests that social experience may shape brain responses to competitive feedback on a much longer timescale than a single fMRI session'
- and the authors twice defer 'additional discussion of these findings' to a separate companion document.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- coordinates_peak - MEDIUM/LOW: only main-text coordinates could be recorded because the Supplemental Information (Tables S1, S2, S5) is not present in papers/; the SDS_i coordinate [48, 8, 25] is printed as such but is anatomically implausible for rmPFC (verified against the rendered PDF page, so this is the article's own text, not an extraction error). | effect_size - HIGH that no standardized effect sizes are given for this experiment; the paper reports t values and p values only. | model_params - HIGH for alpha = 0.1 fixed (stated verbatim in fMRI Analyses: 'we applied a Rescorla-Wagner rule (learning rate 0.1)'). | data_type_fit_to - MEDIUM: inferred from the fact that experiment 1 involved no choices between opponents and that the algorithm was applied to the computer-delivered outcome sequence. | wc_rule9 - MEDIUM: scored Yes because the latent variables (SDS_i, cPE) were analyzed extensively against BOLD, although the 'winning model' was never selected by comparison. | wc_rule10 - MEDIUM: no data/code availability statement; a companion figshare deposit exists but is described as 'additional information', i.e. supplementary text rather than data or code. | citation issue number - HIGH: 26(23) confirmed against data/papers.csv. | sample_size - HIGH for N = 28 men; the paper does not report how many participants were excluded, if any.

---

Study ID `a95a95c67ed06052d_s1` · [Open this study on the review website](../index.html#paper/ligneul2016a)
