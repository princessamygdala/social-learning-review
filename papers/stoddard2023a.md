# Stoddard et al. (2023)

**A computational model reveals learning dynamics during interpretation bias training with clinical applications**

Stoddard, J., Haller, S. P., Costa, V., Brotman, M. A., & Jones, M. (2023). A computational model reveals learning dynamics during interpretation bias training with clinical applications. *Biological Psychiatry: Cognitive Neuroscience and Neuroimaging*, *8*(10), 1033–1040. https://doi.org/10.1016/j.bpsc.2023.03.013

2023 · peer-reviewed journal · [DOI: 10.1016/j.bpsc.2023.03.013](https://doi.org/10.1016/j.bpsc.2023.03.013)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Training to read ambiguous faces more positively decomposed into two separable processes, how strongly feedback was used and how widely it generalized across the expression continuum, with younger participants generalizing more broadly. Symptoms related to learning in opposing ways once their shared negative affectivity was separated out, which indicates that a clinical training procedure works through mechanisms that differ between individuals rather than through a single dose-like effect.

**Research question (LLM generated):** How youths learn to reinterpret ambiguous facial expressions when trained with feedback, and whether that learning relates to irritability and anxiety.

**Study focus (LLM generated):** Interpretation bias learning — learning to shift categorical judgments of ambiguous face emotions from negative (angry) to positive (happy) through reinforcement feedback, and its association with affective psychopathology (irritability, anxiety) in youth.

**Task description:** Youths made forced-choice happy/angry judgments of 15 morphed facial expressions on a continuum from happy to angry; after an initial assessment block, they received corrective feedback across six training blocks encouraging categorization of ambiguous faces as "happy, " followed by a post-training assessment block without feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own categorical judgments and corrective feedback from task ("Right!/Wrong!"). |
| Target (learns about) | Social stimuli — categorical valence (happy vs. angry) of ambiguous facial expressions. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | epsilon_eff_max, σ, θ, g_A, g_H, s, p |
| θ, social parameter | MEDIUM |
| Y, fit to | Choice behavior (binary happy/angry categorical judgments, trial-by-trial). |

## Computational level

**Players:** Single agent (participant), no interactive partner (stimuli are static morphed face images).

**Agent constellation:** Individual (Participants make forced-choice happy/angry judgments of static morphed face images and receive corrective feedback; there is no live social partner, demonstrator, or target agent in the task despite the socially-framed (face emotion) stimuli.)

**Topic (LLM generated):** Mentalizing and social inference; Emotion inference

**Agent goal:**

- Inference: Judging which emotional state (happy or angry) an ambiguous morphed facial expression conveys, at 15 points along a happy-angry continuum.
- Rule acquisition: Acquiring a shifted category boundary between 'happy' and 'angry' through corrective feedback set two morphs toward angry from the individual's own indifference point, with exemplar-based generalization to neighboring morphs.

**Partner type:** none (No social counterpart: stimuli are 15 morphs of a single composite male face from the Karolinska Directed Emotional Faces set; feedback is delivered by the program ('Right!/Wrong! That face was happy/angry').)

**Setting:** lab

**Stimuli:** Morphed face emotion stimuli (composite happy-angry morph continuum from Karolinska Directed Emotional Faces), binary corrective feedback ("Right!/Wrong! That face was happy/angry.")

### Main results and effect sizes

- Main Results:
- Model predicted posttraining indifference point associated with actual posttraining indifference point (r_60 = 0.62, p < .01)
- Age negatively associated with generalization (r_61 = −0.32, p = .01)
- Negative affectivity (shared variance of anxiety + irritability) negatively associated with learning rate (β = −0.11, SE = 0.052, p < .05)
- Anxiety positively associated with learning rate after partialing out negative affectivity (β = 0.16, SE = 0.053, p < .01)
- Parent-reported irritability positively associated with learning rate after partialing out negative affectivity (β = 0.14, SE = 0.068, p < .05)
- Self-reported irritability positively associated with learning rate after partialing out negative affectivity (β = 0.13, SE = 0.060, p < .05)
- Overall regression R² for learning rate model = 0.18; F(4,49) = 2.8, p < .05
- Overall regression R² for generalization model = 0.11; F(4,49) = 1.6, n.s.
- Two-class Gaussian mixture model best fit (BIC = 518.9, entropy = 0.948, Lo-Mendell-Rubin p = .0003): high-generalization group (n = 20, mean σ = 13.88, mean ε_eff_thr = 0.14) vs. variable-learning group (n = 43, mean σ = 3.40, mean ε_eff_thr = 0.22)
- High-generalization group younger than variable-learning group (mean age 13.3 vs. 15.3 years, t_47.6 = 2.67, p = .011)

**Effect sizes:**

- Main Results:
- Model predicted posttraining indifference point associated with actual posttraining indifference point (r_60 = 0.62, p < .01)
- Age negatively associated with generalization (r_61 = −0.32, p = .01)
- Negative affectivity (shared variance of anxiety + irritability) negatively associated with learning rate (β = −0.11, SE = 0.052, p < .05)
- Anxiety positively associated with learning rate after partialing out negative affectivity (β = 0.16, SE = 0.053, p < .01)
- Parent-reported irritability positively associated with learning rate after partialing out negative affectivity (β = 0.14, SE = 0.068, p < .05)
- Self-reported irritability positively associated with learning rate after partialing out negative affectivity (β = 0.13, SE = 0.060, p < .05)
- Overall regression R² for learning rate model = 0.18; F(4,49) = 2.8, p < .05
- Overall regression R² for generalization model = 0.11; F(4,49) = 1.6, n.s.
- Two-class Gaussian mixture model best fit (BIC = 518.9, entropy = 0.948, Lo-Mendell-Rubin p = .0003): high-generalization group (n = 20, mean σ = 13.88, mean ε_eff_thr = 0.14) vs. variable-learning group (n = 43, mean σ = 3.40, mean ε_eff_thr = 0.22)
- High-generalization group younger than variable-learning group (mean age 13.3 vs. 15.3 years, t_47.6 = 2.67, p = .011)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self (own judgments + external feedback) [non-social] |
| Source content | outcome (corrective feedback: "Right!/Wrong!") [non-social] |
| Target type | other (face emotion stimuli — social stimuli depicting emotional expressions) [social] |
| Target content | stimulus (categorical valence of ambiguous facial expressions — happy vs. angry) [social] |

## Algorithmic level

**Winning model:** ALCOVE (attention learning covering map) — modified for IBT: 7 free parameters (ε_eff_max, σ, θ, g_A, g_H, s, p). Connectionist model with Gaussian similarity-based generalization, Rescorla-Wagner error-driven weight updates, and modified Softmax choice rule with asymmetric guessing parameters.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning / category learning

**MB / MF / Bayesian:** N/A

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- ε_eff_max: Maximum effective learning rate (mean = 0.21, median = 0.10; recovery r = 0.76)
- σ: Generalization (standard deviation of Gaussian activation profile, in morph units; mean = 6.73, median = 5.04; recovery r = 0.76)
- θ: Inverse temperature (mean = 4.49, median = 2.72; recovery r = 0.45)
- g_A: Guessing parameter for angry end (mean = 0.060, median = 0.038; recovery r = 0.77)
- g_H: Guessing parameter for happy end (mean = 0.053, median = 0.018; recovery r = 0.88)
- s: Initial weight matrix slope (mean = 0.30, median = 0.18; recovery r = 0.59)
- p: Initial weight matrix indifference point (mean = 7.63, median = 7.89; recovery r = 0.66)  (HIGH — all from Table 2)

**Update rule (LLM generated):**

```text
Supplement 'Model description', Eqs. (7)-(8) (p. 4): δ_k = t_k − v_k (7) ['feedback for each output (t_k) where t_k = 1 if k was the correct answer and t_k = −1 for incorrect']; Δw_jk = ε δ_k a_j(i) (8) ['Learning is modeled by association weight updates following the Rescorla-Wagner model']; output activation Eq. (1): v_k(i) = Σ_{j=1}^{n} a_j(i) w_jk; Gaussian input activation Eq. (2): a_j(i) = exp(−(i − j)²/(2σ²)); effective learning rate Eq. (10): ε_i^eff = ε Σ_j a_j(i)²; choice Eq. (4): p(A) = (1 − g_A − g_H) exp(v_A)/(exp(v_A) + exp(v_H)) + g_H
```

**Social parameter(s):** MEDIUM — no parameter is explicitly social; σ governs generalization across face morphs but is not inherently social

**Social parameter, fitted value:** MEDIUM

### Model comparison

- Variant testing in development sample (n = 28):
- 1. Softmax only (no guessing) — Sum -LL = 1915.4, 5 params
- 2. Softmax + symmetric guessing (g) — Sum -LL = 1885.6, 6 params
- χ²(28) = 59.7, p < .001 vs. model 1
- 3. Softmax + asymmetric guessing (g_A, g_H) — Sum -LL = 1863.5, 7 params
- χ²(28) = 44.2, p = .006 vs. model 2 (WINNING)
- 4. Logistic initial weights variant — Sum -LL = 1871.0, 7 params
- χ²(0) = 15.2, p < .001 worse than linear initial weights

**Comparison metric:** Log-likelihood ratio test (χ² on sum of log-likelihoods), BIC for mixture model class selection.

**Fitting method:** Individual-level fit; maximum likelihood estimation via fmincon in MATLAB with 500 random starts per participant.

**Fitted data:** Choice behavior (binary happy/angry categorical judgments, trial-by-trial).

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A — no neuroimaging in this study.

**Key regions:** N/A — no neuroimaging.

### Peak coordinates (MNI)

N/A — no neuroimaging.

## Study methodology, limitations and future directions

**Study design:** experiment (interpretation bias training with feedback shifting ambiguous-face judgments from angry toward happy)

**Intervention:** interpretation bias training (IBT; cognitive bias modification, single session)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** clinical (8–22)

**Sample size:** N = 71 total recruited; N = 63 with acceptable data for computational modeling (8 excluded for poor performance); of 63, N = 54 had symptom dimension scores for regression analyses. Age range 8–22 years, mean 14.68 (SD 3.23); 44% female. Clinical sample: 21 DMDD, 16 ADHD, 9 anxiety disorders, 17 no major psychopathology. Development/validation sample: N = 28 youths with DMDD.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported (HIGH — no mention of preregistration in the paper)

**Role of modeling:** mediator / correlate (ALCOVE parameters measured during IBT were regressed on individual differences: lower learning rate was associated with higher negative affectivity (shared anxiety/irritability), and lower generalization (better face discrimination) was associated with increasing age.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Limitations of this experiment are the modestly sized sample of children and adolescents who have known difficulty with general task engagement"
- "these participants completed a functional magnetic resonance imaging task using these stimuli a few days before this experiment, which may have affected engagement"
- "this study may be vulnerable to type II error in detecting associations between model-based measures of learning and psychopathology"
- "another limitation of the current model build is the requirement of learning to segregate cognitive processes to determine expected valence apart from other sources affecting response probabilities modeled by the choice rule"
- "this work assesses only concurrent clinical associations and not the associations between learning dynamics and clinical response to IBT."

**Future directions (from the paper):**

- This work assesses only concurrent clinical associations and not the associations between learning dynamics and clinical response to IBT, which is an important direction for future work.
- Integrating reaction time into modeling choice data will improve both this model of associative learning and other models of simple categorical identification.
- Differences in learning styles suggest that these may need to be accounted for in recruitment and analysis.
- Indeed, generalization itself may be an alternative treatment target, specifically improving an individual's precision in emotional categorization and learning.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

---

Study ID `a51c8ed5a90786abc_s1` · [Open this study on the review website](../index.html#paper/stoddard2023a)
