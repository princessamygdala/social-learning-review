# Hosseinnezhad et al. (2026)

**The Role of Alexithymia in Social Learning and Feedback-Driven Social Inferences**

Hosseinnezhad, M., Golbabaei, S., Bigham, M. R., & Borhani, K. (2026). The role of alexithymia in social learning and feedback-driven social inferences. Computational Psychiatry, 10(1), 35-57. https://doi.org/10.5334/cpsy.153

2026 · peer-reviewed journal · [DOI: 10.5334/cpsy.153](https://doi.org/10.5334/cpsy.153)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether individuals with high versus low alexithymia differ in learning, from trial-by-trial feedback, the value of conflicting verbal and visual emotional cues when inferring another person's emotion.

**Study focus (LLM generated):** Feedback-driven social (emotional) inference learning in alexithymia: whether individuals high vs low in alexithymia differ in learning, from trial-by-trial correct/incorrect feedback, which of two conflicting social cues (a target's facial expression in a silent video vs a written caption describing an event) predicts each target's true emotion (Zaki et al., 2016 emotional learning task); learning rates from Q-learning and drift-diffusion decision parameters compared between groups and correlated with TAS-20 facets and empathy (IRI)

**Task description:** Participants completed the emotional learning task (Zaki et al., 2016): on each of 144 trials they saw a 5-s silent video segment of one of three real people recounting a positive or negative life event, paired with an incongruent caption (positive video with negative sentence or vice versa), and judged whether the target felt positive or negative, then received correct/incorrect feedback. For one target the facial (visual) cue was correct on 87.5% of trials, for a second target the caption was correct on 87.5%, and for a third (unpredicted) target neither cue was reliable, so participants had to learn from feedback which cue to trust for each target.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; correct/incorrect feedback on the inferred emotion of a pre-recorded social target whose facial and verbal cues conflict |
| Target (learns about) | other; which cue channel (facial expression vs written caption) reliably reveals each target's true emotional state |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_visual, alpha_caption (target/condition-specific learning rates), β (inverse temperature); initial Q fixed at 0.5 |
| Y, fit to | choice behavior (Q-learning); choice accuracy and response times (DDM) |

## Computational level

**Players:** Single agent (participant), multi-target (3 pre-recorded social targets, 2 female; non-interactive video stimuli); participants grouped as high alexithymia (n = 30) vs low alexithymia (n = 30)

**Agent constellation:** Dyadic-observation

**Topic (LLM generated):** Mentalizing and social inference; Advice, instruction and communicated information; Emotion inference; Social cue integration

**Agent goal:**

- Prediction: Predicting whether the facial cue or the caption will be confirmed as correct by feedback for each target (Q values for the visual and caption strategies with per-cue learning rates)
- Inference: Inferring whether each target feels positive or negative from conflicting visual and verbal cues on each trial
- Evaluation: Evaluating how much to weight the facial versus the caption channel for each target, with drift rate, starting-point bias and boundary separation characterizing the evidence accumulation toward each cue

**Partner type:** human (Three real social targets (two female) shown in silent pre-recorded video segments recounting positive or negative life events, paired with incongruent captions; targets never interact and feedback is experimenter-determined by a per-target cue-reliability schedule)

**Setting:** lab

**Stimuli:** silent 5-s video clips of real people's faces/upper shoulders while recounting positive or negative autobiographical events (3 targets, 48 clips each), paired with incongruent Farsi sentences describing emotional events; binary correct/incorrect feedback; TAS-20, BDI-II and IRI-16 questionnaires

### Main results and effect sizes

- Bin-based accuracy (2 group x 3 condition x 4 block mixed ANOVA): high-alexithymia (HA) group made fewer correct responses than the low-alexithymia (LA) group (main effect of group, F(1,58) = 4.756, partial eta-squared = .076; LA M = 7.628 vs HA M = 6.989 correct per 12-trial bin); accuracy improved across blocks (block, partial eta-squared = .223) in the visual-correct and caption-correct but not the unpredicted condition (condition x block, partial eta-squared = .075); visual-correct and caption-correct conditions exceeded the unpredicted condition (d = 1.139 and d = .788) and did not differ from each other (d = .073); no group x condition or group x block interactions
- Trial-level logistic mixed models replicated this: group x condition interactions for caption-correct (b = -.491) and visual-correct (b = -.345), LA outperforming HA in both
- Correlations: total correct responses with TAS-20 r = -.297, DIF r = -.287, EOT r = -.269; caption-correct accuracy with DIF r = -.294; visual-correct accuracy with EOT r = -.292 and with IRI fantasy r = .275; fantasy with total correct r = .292 (Table S4 gives the sign as positive; the Results text prints it as negative)
- Q-learning (winning model 4, two learning rates): no group x condition interaction on learning rates (F(1,58) = .949, partial eta-squared = .006), no main effect of group (F(1,58) = 3.510, p = .066, partial eta-squared = .057) or condition (partial eta-squared = .024); inverse temperature did not differ between groups (HA M = 7.483, SD = 8.354; LA M = 8.013, SD = 8.229; t(58) = 0.248); caption learning rate correlated negatively with DIF (r = -.321) and DDF (r = -.261); visual learning rate uncorrelated with questionnaires
- Drift-diffusion model (fast-dm): HA had larger boundary separation than LA (F(1,58) = 13.778, partial eta-squared = .192; HA M = 1.354 vs LA M = 1.168); group x condition interactions for relative starting point (partial eta-squared = .115; HA > LA in visual-correct condition, d = 0.568; caption-correct d = -.326) and for drift rate (partial eta-squared = .112; HA > LA in visual-correct condition, d = .721; caption-correct d = -.352); main effect of condition on drift rate (partial eta-squared = .079; caption-correct M = .553 vs visual-correct M = .269); no group differences in non-decision time (d = 0.355) or response execution (d = 0.400)
- Boundary separation correlated with TAS-20 (visual r = .432, caption r = .389), DIF (.451/.414), DDF (.466/.379) and IRI personal distress (.274/.355); visual-condition drift rate correlated with TAS-20 (r = .340), DIF (.334), DDF (.382) and personal distress (.344); caption-condition drift rate with fantasy (r = .298)

**Effect sizes:**

- partial eta-squared: group on accuracy .076; block .223; condition .336; condition x block .075; learning-rate group x condition .006; learning-rate group .057; DDM boundary separation group .192; DDM starting point group x condition .115; DDM drift group x condition .112; DDM drift condition .079. Cohen's d: visual-correct vs unpredicted 1.139; caption-correct vs unpredicted .788; visual vs caption .073; HA vs LA starting point (visual) 0.568, (caption) -.326; HA vs LA drift (visual) .721, (caption) -.352; non-decision time 0.355; response execution 0.400. Pearson r: total accuracy with TAS-20 -.297, DIF -.287, EOT -.269, fantasy .292; caption-correct accuracy with DIF -.294; visual-correct accuracy with EOT -.292, fantasy .275; caption learning rate with DIF -.321, DDF -.261; boundary separation with TAS-20 .432 (visual) / .389 (caption), DIF .451/.414, DDF .466/.379, PD .274/.355; visual drift rate with TAS-20 .340, DIF .334, DDF .382, PD .344; caption drift with fantasy .298. Mixed-model b: group x caption-correct -.491, group x visual-correct -.345 (logistic, trial level).

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (three pre-recorded social targets; feedback on the target's actual emotion is experimenter-assigned according to a fixed cue-reliability schedule per target) [social] |
| Source content | outcomes (correct/incorrect feedback on the emotion inference) together with the stimulus (conflicting facial-expression video and emotional caption) [social] |
| Target type | other (each of the three social targets) [social] |
| Target content | state (mental state; the target's felt emotion, operationalized as the value of relying on the target's visual vs verbal cue, i.e., the reliability of each cue channel for that target) [social] |

## Algorithmic level

**Winning model:** Q-learning, Model 4: 2 learning rates by target/condition (alpha_visual, alpha_caption), 1 inverse temperature beta, initial Q fixed at 0.5. Q_i, t = Q_i, t-1 + alpha_k x (r_t - Q_i, t-1); P_i, t = exp(beta Q_i, t) / sum_i exp(beta Q_i, t). A separate drift-diffusion model (fast-dm; drift rate, boundary separation and relative starting point free per condition) was fit to accuracy and RT as a decision model.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning (Rescorla-Wagner delta rule with softmax choice); drift-diffusion model (separate, non-learning decision model)

**Class:** prediction error learning (cue-reliability value updating); evidence accumulation (DDM)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Winning Q-learning Model 4 (individual MLE, SLSQP, 50 starts): alpha_visual [S] (learning rate for the visual-correct target; bounded [0,1]; group means shown only in Figure 4, not reported numerically), alpha_caption [S] (learning rate for the caption-correct target; bounded [0,1]; group means in Figure 4 only), beta (inverse temperature; bounded [0,20]; HA M = 7.483, SD = 8.354; LA M = 8.013, SD = 8.229). Initial Q fixed at 0.5. Other models add alpha+/alpha- (PE-sign split) or free initial values Q0 in [0,1]. DDM (fast-dm): drift rate v per condition (caption-correct M = .553, visual-correct M = .269, across groups), boundary separation a per condition (HA M = 1.354, LA M = 1.168), relative starting point z_r per condition (means not reported numerically), non-decision time t0 and response-execution parameter fixed across conditions (group means not reported).

**Update rule (LLM generated):**

$$
Q_i, t = Q_i , t -1 + \alpha _i \times  (r_t - Q_i , t -1)
$$

**Social term (LLM generated):**

```text
No separate social parameter: r_t is the feedback about whether the target person's facial expression or the accompanying verbal caption revealed that person's emotion, and α_visual / α_caption are the learning rates for the two social-cue channels ('an alternative two-learning-rate model, in which separate learning rates were estimated for the visual and caption targets (models 4-6)'). Fitted β: HA M = 7.483, LA M = 8.013; the two α group means are shown only in Figure 4.
```

**Social parameter(s):** alpha_visual and alpha_caption: learning rates for updating the value of relying on the target's facial-expression cue vs verbal-caption cue, i.e., how quickly the participant learns which social cue channel reveals a given target's emotion. The DDM relative starting point per condition indexes prior bias toward responding from the visual vs verbal cue. No parameter contrasts social with non-social learning; all parameters are social only insofar as the task is.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: single learning rate, Q0 fixed at 0.5 | Q-learning | 2 | BIC (mean 111.930) |
| Model 2: single learning rate split by PE sign (alpha+, alpha-), Q0 fixed at 0.5 | Q-learning | 3 | BIC (mean 115.659) |
| Model 3: single learning rate, initial values Q0 freely estimated (constrained to sum to 1) | Q-learning | 3 (alpha, beta, Q0; count inferred) | BIC (mean 115.372) |
| Model 4 (winning): separate learning rate per target/condition (alpha_visual, alpha_caption), Q0 fixed at 0.5 | Q-learning | 3 | BIC (mean 109.161) |
| Model 5: four learning rates (alpha-visual, alpha+visual, alpha-caption, alpha+caption), Q0 fixed at 0.5 | Q-learning | 5 | BIC (mean 116.666) |
| Model 6: separate learning rate per target/condition, Q0 freely estimated | Q-learning | 4 or 5 (alpha_visual, alpha_caption, beta, Q0 per option; count inferred) | BIC (mean 109.966; delta BIC vs Model 4 = .805) |
| Drift-diffusion model (fast-dm, Kolmogorov-Smirnov fit): drift rate v, boundary separation a, relative starting point z_r free across the three conditions; non-decision time and other parameters fixed across conditions | drift-diffusion | not stated (at least 3 x 3 condition-specific plus t0 and any fixed parameters) | none (no model comparison; single DDM fit as complementary analysis) |

**Comparison metric:** BIC (subject-level, compared across the six Q-learning models; Model 4 had significantly lower BIC than all models except Model 6, p < .05, and a lower mean BIC than Model 6 by 0.805). No model comparison for the DDM.

**Fitting method:** individual-level-fit (Q-learning: maximum likelihood via Python SLSQP with 50 random starting points; DDM: per-participant fast-dm with Kolmogorov-Smirnov optimization)

**Fitted data:** choice behavior (Q-learning); choice accuracy and response times (DDM)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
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

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioural (laboratory, laptop)

**Population:** healthy adults (university students) selected into high-alexithymia (TAS-20 >= 61) and low-alexithymia (TAS-20 <= 36) extreme groups; BDI-II > 20 excluded; subclinical trait comparison (18-35 years (high alexithymia M = 23.12, SD = 3.09; low alexithymia M = 25.37, SD = 4.35))

**Sample size:** N = 60 (30 high alexithymia, TAS-20 >= 61, 16 female, mean age 23.12, SD 3.09; 30 low alexithymia, TAS-20 <= 36, 16 female, mean age 25.37, SD 4.35; all aged 18-35); selected from 1,080 screened volunteers, 78 invited, 18 excluded (BDI-II > 20, reliance on a single cue n = 8, instruction non-adherence n = 10); G*Power target 58

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- we adopted a threshold-based grouping into high- and low-alexithymia cohorts. However, this design choice substantially constrained recruitment (eligible participants are scarce near the thresholds), resulting in a sample size smaller than ideal and reduced power for between-group contrasts
- The verbal feedback in our study was presented as text, potentially reducing its intensity compared to the visual cues, which were faces. Future studies might consider using auditory cues for verbal feedback, enhancing ecological validity and the intensity comparability with visual cues
- whereas our trials presented conflicting visual and caption cues following Zaki et al. (2016), future research could incorporate trials with congruent or single cues to investigate group differences when no conflict exists
- While our focus was on social learning at the behavioral level, future studies should explore the neural substrates underlying social learning in individuals with high alexithymia
- our use of fast-dm and classical drift-diffusion modeling. These approaches assume independence across participants and fit each individual separately, which can limit power to detect between-group effects. In contrast, hierarchical Bayesian DDMs estimate group- and subject-level parameters jointly with partial pooling ... Given our limited sample size, these advantages may help explain the absence of reliable group differences in the drift-starting-point interaction
- we cannot make such inference [about weighting of visual vs verbal priors] directly from our results, and it should be examined by Bayesian models in the future

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- learning_mode_description (the paper does not use source/target language; coding the target content as a mental state operationalized through cue reliability is my inference; MEDIUM); all_models_tested n_params for Models 3 and 6 (the paper never states parameter counts; inferred from the model descriptions and the sum-to-1 constraint on Q0; MEDIUM); all_models_tested DDM parameter count (not stated; LOW); model_params fitted learning-rate means (shown only in Figure 4, which I could not read from the text file; MEDIUM); model_mb_mf (MF is my classification of a Q-learning delta rule; the paper does not use the term; HIGH for the model form, MEDIUM for the label); social_param (no parameter is explicitly labelled social by the authors; MEDIUM); wc_rule2 (six models are all Q-learning variants; scored Yes because they instantiate competing hypotheses about learning-rate structure and priors; MEDIUM); wc_rule5 (recovery method and r > .70 stated in main text and Supplement 4 with a Figure S1 correlation matrix that I could not view; HIGH on the claim, MEDIUM on verification); wc_rule10 (code shared on OSF; raw data sharing not stated; HIGH for code); outcome_modality (no monetary or other incentive is described; MEDIUM); publication_type (manifest says preprint, but the file is the typeset Computational Psychiatry article, volume 10 issue 1 pages 35-57, 2026; HIGH for peer-reviewed journal); population_age_range (18-35 stated for both groups; HIGH).

---

Study ID `470e0b2be5135cfab_s1` · [Open this study on the review website](../index.html#paper/hosseinnezhad2026a)
