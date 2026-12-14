# Kruppa et al. (2019)

**Neural modulation of social reinforcement learning by intranasal oxytocin in male adults with high-functioning autism spectrum disorder: A randomized trial**

Kruppa, J. A., Gossen, A., Oberwelland Weiß, E., Kohls, G., Großheinrich, N., Cholemkery, H., Freitag, C. M., Karges, W., Wölfle, E., Sinzig, J., Fink, G. R., Herpertz-Dahlmann, B., Konrad, K., & Schulte-Rüther, M. (2019). Neural modulation of social reinforcement learning by intranasal oxytocin in male adults with high-functioning autism spectrum disorder: A randomized trial. *Neuropsychopharmacology*, *44*(4), 749–756. https://doi.org/10.1038/s41386-018-0258-7

2019 · peer-reviewed journal · [DOI: 10.1038/s41386-018-0258-7](https://doi.org/10.1038/s41386-018-0258-7)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: preregistered, fMRI / pharmacological · neural, Clinical or lesion, Pharmacology, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Oxytocin improved learning when either the target or the feedback was social in the autistic group and strengthened accumbens coupling with prediction errors for social feedback, while in the comparison group its effect ran in the opposite direction. This is consistent with a baseline-dependent action in which oxytocin bolsters social reward signaling where it is initially weak and disrupts it where it is already intact.

**Research question (LLM generated):** Whether oxytocin improves learning from social stimuli and social feedback in autistic adults and changes reward prediction error signaling in nucleus accumbens.

**Study focus (LLM generated):** Social reinforcement learning — how intranasal oxytocin modulates learning from social versus non-social reinforcing feedback and associated reward prediction error (RPE) signals in the nucleus accumbens in adults with ASD versus healthy controls.

**Task description:** Participants viewed a learning target (face video or fractal video) and indicated by button press whether it belonged to category A or B, then received probabilistic (75%) reinforcing feedback that was either social (person smiling and giving thumbs-up) or non-social (fractal with green checkmark). Three conditions varied the social nature of target and feedback: SN (social target, non-social feedback), NS (non-social target, social feedback), NN (non-social target, non-social feedback).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Source: world/other; reinforcing probabilistic feedback — social (video of person smiling/thumbs-up) or non-social (fractal with checkmark/cross) |
| Target (learns about) | Target: other/world; category membership (A vs. B) of social targets (face videos) or non-social targets (fractal videos) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate); β (inverse temperature) fixed |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), no interactive partner. Two groups: ASD (n=15) and healthy controls (n=24). Within-subjects crossover for oxytocin vs. placebo.

**Agent constellation:** Dyadic-observation (No live social partner; the 'social' manipulation is entirely in the stimulus/feedback (video clips of a person or fractals), a purely computerized probabilistic reinforcement learning task.)

**Topic (LLM generated):** Advice, instruction and communicated information; Modulators and contexts of learning; Evaluative feedback from an agent; Pharmacological intervention

**Agent goal:**

- Prediction: Predicting whether the chosen category label will be reinforced on this trial; the trial-wise Q-learning reward prediction error derived from this expectation is the regressor against nucleus accumbens activity.
- Rule acquisition: Acquiring the arbitrary assignment of each learning target (face video or fractal video) to category A or B from 75% probabilistic feedback, with no underlying rule available other than the feedback itself.

**Partner type:** human (A filmed male or female person delivering the reinforcing gesture (smile plus thumbs-up) or the neutral gesture; pre-recorded video, no live interaction or contingency between the person and the participant.)

**Setting:** lab

**Stimuli:** Video clips of male/female faces (neutral expression for targets; smiling with thumbs-up for social feedback), colored fractal videos (non-social targets/feedback), probabilistic reinforcement (75% contingency).

### Main results and effect sizes

- Main Results:
- ASD showed enhanced learning with social targets under OXT vs. PLC: SN 81.20% vs. NN 72.07% (treatment x task interaction: $\eta_p^2$ = .20)
- ASD showed enhanced learning with social feedback under OXT in second interval: NS 81.00% vs. NN 71.29% ($\eta_p^2$ = .44 for interval 2)
- ASD showed enhanced learning with social targets under OXT in second interval: SN 87.09% vs. NN 71.29% ($\eta_p^2$ = .44)
- OXT enhanced RPE–NAcc correlation for social feedback in ASD: NS 3.48 vs. NN −1.12 ($\eta_p^2$ = .73)
- HC showed RPE–NAcc correlation for social feedback under PLC: NS 2.90 vs. NN −1.14 ($\eta_p^2$ = .26)
- Group x social target x treatment interaction in NAcc: [−8 8 −10], Z = 4.02 ($\eta_p^2$ = .24 for ASD OXT social target)
- HC showed reduced RPE–NAcc correlation for social targets under OXT: SN −0.70 vs. NN 2.72 ($\eta_p^2$ = .27)
- Negative correlation between NAcc activation and Reward Dependence (TCI-140 RD) in ASD under OXT: [−12 12 −6], Z = 3.27

**Effect sizes:**

- $\eta_p^2$ = .20 (treatment x task in ASD); $\eta_p^2$ = .44 (task x treatment x interval, interval 2, ASD); $\eta_p^2$ = .73 (RPE–NAcc for social feedback in ASD under OXT); $\eta_p^2$ = .26 (RPE–NAcc for social feedback in HC under PLC); $\eta_p^2$ = .24 (RPE–NAcc for social target in ASD under OXT); $\eta_p^2$ = .27 (RPE–NAcc for non-social > social target in HC under OXT); $\eta_p^2$ = .11 (overall SN task OXT > PLC across groups); $\eta_p^2$ = .08 (treatment x task x interval across groups)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (video of person giving thumbs-up/smiling) or world (colored fractal with check/cross) [social in NS condition; non-social in NN/SN conditions] |
| Source content | outcome (positive reinforcement vs. neutral feedback) [non-social] |
| Target type | other (video of person with neutral expression) or world (colored fractal) [social in SN condition; non-social in NN/NS conditions] |
| Target content | stimulus (category membership of learning target — A vs. B) [non-social] |

## Algorithmic level

**Winning model:** Q-learning with softmax decision function (1 free parameter: $\alpha$ learning rate; $\beta$ fixed)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- $\alpha$ (learning rate): free parameter, estimated per subject via MLE. Represents the extent to which RPE is used to update the value of an option. 0 ≤ $\alpha$ ≤ 1. Mean fitted values not reported.
- $\beta$ (inverse temperature): fixed (value not specified). Represents exploration–exploitation balance.
- Q-values: initially set to zero for all stimulus–response combinations.
- Reward coding: +1 for positive reinforcement, 0 for neutral feedback.

**Update rule (LLM generated):**

```text
Q_{t+1}(c_t) = Q_t(c_t) + α*δ_t; δ_t = r_t − Q_t(c_t); Q^A_{t=1} = Q^B_{t=1} = 0; P^A_t = e^{Q_A(t)/β} / (e^{Q_A(t)/β} + e^{Q_B(t)/β}) [Supplement, 'Computational model' (docx equation objects: 'δt=rt- Qt (ct)', 'Qt+1 (ct)= Qt (ct)+ α*δt', 'PAt=eQA(t)/β/(eQA(t)/β + eQB(t)/β)')]
```

**Social parameter(s):** None explicitly — the model has no dedicated social parameter. Social modulation is tested at the task-condition level (social vs. non-social feedback/target), not within the model itself.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Q-learning with softmax | Q-learning | 1 | MLE |

**Comparison metric:** MLE (maximum likelihood estimation). No formal model comparison reported — only one model was fitted.

**Fitting method:** individual-level-fit (MLE per subject to estimate $\alpha$; $\beta$ fixed)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — feedback events parametrically modulated by trial-wise individual RPE values; target phase parametrically modulated by Q-values. Second-level flexible factorial ANOVA.

**Analysis type:** both (whole-brain at p < .05 cluster-corrected, p < .001 voxel level; ROI analysis of NAcc and amygdala at p < .05 FWE-corrected for ROI)

**Contrasts:**

- RPE correlation with brain activation during feedback phase across all groups/conditions > baseline (whole-brain)
- Group x social feedback x treatment interaction in NAcc ROI: [ASD OXT (NS > NN)] vs. [HC OXT (NS > NN)]
- Group x social target x treatment interaction in NAcc ROI: [ASD OXT (SN > NN)] vs. [HC OXT (SN > NN)]
- Brain–behavior correlation: OXT_NS > PLC_NS with TCI-140 RD in ASD (NAcc ROI)

**Key regions:** NAcc, putamen, OFC, ACC, amygdala, precuneus, cerebellum, thalamus

**Regions, atlas parcels of the reported peaks (LLM generated):** PCC/precuneus, TPJ, vmPFC, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Precuneus L | −4 | −58 | 18 |
| Mid occipital L | −42 | −72 | 34 |
| Angular gyrus R | 48 | −70 | 34 |
| Precuneus R | 6 | −56 | 18 |
| Mid occipital R | 24 | −92 | 8 |
| Sup occipital R | 14 | −94 | 22 |
| Mid cingulum L | −6 | −34 | 38 |
| Mid cingulum R | 2 | −36 | 42 |
| Medial OFC L | −6 | 50 | −8 |
| Calcarine R | 8 | −82 | 8 |
| Accumbens R | 10 | 6 | −8 |
| Putamen R | 22 | 8 | −8 |
| Lingual L | −10 | −74 | −4 |
| Putamen L | −16 | 2 | −10 |
| Frontal superior L | −18 | 30 | 52 |
| Temporal inferior L | −52 | −48 | −8 |
| Frontal inf orb L | −36 | 36 | −12 |
| Mid OFC L | −42 | 48 | 0 |
| Cerebellum 9 L | −4 | −52 | −44 |
| Cerebellum crus1 L | −42 | −68 | −32 |
| Thalamus R | 4 | −12 | −2 |
| Left NAcc (group x social feedback x treatment) | −8 | 10 | −10 |
| Left NAcc (group x social target x treatment) | −8 | 8 | −10 |
| Left NAcc (brain–behavior, RD correlation) | −12 | 12 | −6 |

## Study methodology, limitations and future directions

**Study design:** experiment (social vs nonsocial learning target and feedback (SN/NN/NS conditions); ASD vs HC group)

**Intervention:** intranasal oxytocin (20 IU) vs placebo (double-blind crossover)

**Field of study:** Pharmacology, Neuroscience

**Method:** fMRI (pharmacological fMRI with intranasal oxytocin, randomized double-blind placebo-controlled crossover)

**Population:** mixed (18–26)

**Sample size:** N = 39 (24 HC, 15 ASD); all male; aged 18–26 years. Originally randomized: N = 60 (35 HC, 25 ASD); 21 excluded for various reasons (dropout, brain abnormality, technical problems, guessing treatment, poor performance, medication).

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (ClinicalTrials.gov #NCT01712464, registered before recruitment)

**Role of modeling:** outcome / biomarker (The model-derived RPE-to-NAcc correlation was enhanced for social feedback under oxytocin (vs placebo) in the ASD group, whereas controls showed the social-feedback enhancement under placebo.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Average severity of deficits in reciprocal social behavior was moderate
- all participants were male and very high functioning with respect to cognitive abilities — findings only apply to this subgroup
- generalization to the broader ASD population should be tested in future studies
- replication with larger samples including women and individuals with lower functioning ASD warranted
- focus on children and adolescents needed
- more research into comorbid conditions necessary (e.g., ADHD, social anxiety)
- future studies should include fully social conditions (social feedback and target)
- no fully social condition included due to time constraints.

**Future directions (from the paper):**

- Future studies are warranted that investigate whether oxytocin can potentiate social learning when combined with behavioral therapies, resulting in greater treatment benefits than traditional behavior-only approaches.
- A replication of our data with larger samples including women and individuals with lower functioning ASD, as well as a focus on children and adolescents, is warranted.
- Future studies using a similar experimental design probably should include fully social conditions (i.e., social feedback and target) which may yield even stronger effects and are more comparable to real-life situations.
- Future studies should directly test the differential contributions of reinforcing and aversive feedback on OXT-induced effects.
- Well-controlled studies which systematically combine social learning opportunities with OXT administration are lacking but are urgently needed to further elucidate this issue.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: partly; context: partly |
| Algorithmic | general; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_params: MEDIUM — $\beta$ described as fixed but exact value not reported; mean fitted $\alpha$ values not reported
- social_param: HIGH — explicitly no social parameter in the model; social modulation tested at task-condition level only
- winning_model: MEDIUM — only model tested, not "winning" via comparison

---

Study ID `a2288ea970dce3aa7_s1` · [Open this study on the review website](../index.html#paper/kruppa2019a)
