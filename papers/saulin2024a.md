# Saulin et al. (2024), Study 1 of 2

**Connected in bad times and in good times: Empathy induces stable social closeness**

Saulin, A., Ting, C.-C., Engelmann, J. B., & Hein, G. (2024). Connected in bad times and in good times: Empathy induces stable social closeness. *The Journal of Neuroscience*, *44*(23), e1108232024. https://doi.org/10.1523/JNEUROSCI.1108-23.2024

2024 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.1108-23.2024](https://doi.org/10.1523/JNEUROSCI.1108-23.2024) · [code/repository](http://mbb-team.github.io/VBA-toolbox/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: Study 1 · [Study 2](saulin2024b.md)

Tags: preregistered, code available, fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Closeness built through empathy persisted when the reinforcing events largely stopped, and the model captured this by shifting what counted as the expected outcome rather than by resistance to unlearning, with that recalibration engaging inferior frontal, insular and temporoparietal regions. Bonds formed through empathy are maintained by moving the reference point rather than by an association that simply refuses to extinguish.

**Research question (LLM generated):** Whether closeness to a stranger acquired by witnessing their pain fades once the painful events become rare.

**Study focus (LLM generated):** Empathy learning / social closeness learning — investigating how empathy-related social closeness is formed through observing another's pain and whether it resists extinction when pain stimulation decreases.

**Task description:** Participants observed a stranger (confederate) receive painful or nonpainful stimulation across acquisition (80% pain) and extinction (20% pain) blocks, rating their emotional reaction and felt social closeness to the other person on each trial.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other's pain/nonpain stimulation (social; observed outcomes for another person) |
| Target (learns about) | Own felt social closeness to the other person (social; affective state toward other) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, ω |
| θ, social parameter | omega |
| Y, fit to | self-report ratings (trial-by-trial social closeness ratings on continuous scale) |

## Computational level

**Players:** Single agent (participant), dyadic (female stranger confederate as pain recipient); within-subject treatment vs control conditions with two different confederates.

**Agent constellation:** Dyadic-observation (Participant passively observes a stranger confederate receive painful or nonpainful stimulation across acquisition and extinction blocks; no reciprocal live exchange between participant and confederate.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Empathy and vicarious experience; Social affiliation and relational value

**Agent goal:**

- Prediction: Predicting whether the observed partner will receive painful or non-painful stimulation on the coming trial, and predicting one's own expected closeness, the discrepancy forming the prediction error that drives the closeness update.
- Evaluation: Updating trial-by-trial how socially close the participant feels to that specific partner, reported by moving a mannequin representing the self toward or away from one representing the other.

**Partner type:** human (Two trained female student confederates posed as naive participants and sat next to or beside the participant; the pain stimulation they ostensibly received and its schedule were experimenter-controlled.)

**Setting:** lab

**Stimuli:** Visual flash symbols representing painful vs nonpainful stimulation of partner, continuous slider scales for emotion and closeness ratings.

**Keywords:** aIns, empathy, fMRI, IFG, reinforcement learning, social closeness, STS, TPJ

### Main results and effect sizes

- Empathy-related social closeness increased in acquisition block and resisted extinction (no significant decline from Block 1 to Block 2 in treatment condition; t(45)=-0.96, p=0.344, log(BF)=-1.40 for fMRI study; t(26)=1.29, p=0.208, log(BF)=-0.85 for replication)
- Individual calibration model was winning model with EP>99% and EF=97% in fMRI study, replicated in behavioral study (EP=1, EF=0.89)
- Recalibration parameter omega was larger in extinction than acquisition block (fMRI: T(45)=2.753, p=0.009, CI=[0.054, 0.345])
- Neural recalibration related to activation in left IFG/aIns (x=-32, y=16, z=18, t(44)=4.73, p=0.001, k=269) and bilateral STS/TPJ (left: x=-66, y=-26, z=0, t(44)=5.62, p<0.001, k=517; right: x=60, y=-16, z=10, t(44)=6.56, p<0.001, k=471)
- IFG/aIns beta x trial type interaction on closeness ratings: chi2=5.64, p=0.018, beta=-0.18, SE=0.07
- STS/TPJ beta x trial type interaction on closeness ratings: chi2=6.43, p=0.011, beta=-0.08, SE=0.03

**Effect sizes:**

- See effect sizes inline above. Key: condition effect on closeness beta=0.087, SE=0.020; block effect beta=0.140, SE=0.020; condition x block interaction beta=-0.149, SE=0.030. Trait empathy predicted emotion ratings: beta=0.53, SE=0.15.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (stranger/confederate) [social] |
| Source content | outcome (pain vs nonpain stimulation observed) [social] |
| Target type | other (stranger/confederate) [social] |
| Target content | state (felt social closeness to the other) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with individual calibration (recalibration parameter omega; 1 LR alpha, 1 omega) - delta_t = |R_t - omega| - SocialCloseness_{t-1} - SocialCloseness_t = SocialCloseness_{t-1} + alpha x delta_t - R=1 for reinforced (pain), R=0 for nonreinforced (nonpain)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (with context-dependent outcome recalibration)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate): single learning rate for updating social closeness. Mean fitted values not reported in main text.
- omega [S] (recalibration parameter): recalibrates the outcome value of reinforced/nonreinforced trials; larger omega means nonreinforced trials more likely to produce positive PE and sustain closeness. Mean fitted values not reported in main text (median and spread in Extended Data Fig. 3-3, not accessible).

**Update rule (LLM generated):**

```text
SocialCloseness_t = SocialCloseness_{t−1} + α × δ_t (Eq. 2); with the recalibrated prediction error δ_t = |R_t − ω| − SocialCloseness_{t−1} (Eq. 4) (Materials and Methods, 'Computational modeling', J Neurosci 44(23):e1108232024, p. 6-7)
```

**Social term (LLM generated):**

```text
δ_t = |R_t − ω| − SocialCloseness_{t−1} (Eq. 4), where R_t = 1 for reinforced feedback (painful stimulation of the partner) and 0 for nonreinforced feedback; 'δ = (R − ω) − SocialCloseness_{t−1} if R = 1 and δ = ω − SocialCloseness_{t−1} if R = 0' (Fig. 3C legend, p. 8)
```

**Social parameter(s):** omega — recalibration parameter that adjusts the subjective value of observing another's pain vs nonpain, enabling sustained social closeness during extinction; captures the extent to which empathy-related feedback signals are recalibrated across learning contexts.

**Social parameter, fitted value:** omega

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Basic model | Rescorla-Wagner | 1 | LAME/BMS EP |
| Differential model | Rescorla-Wagner (dual LR) | 2 | LAME/BMS EP |
| Individual calibration model | Rescorla-Wagner + recalibration | 2 | LAME/BMS EP |
| General recalibration (1 omega) | RW + recalibration | 2 | LAME/BMS EP |
| Condition-specific recalibration | RW + recalibration | 3 | LAME/BMS EP |
| Block-specific recalibration | RW + recalibration | 3 | LAME/BMS EP |
| Condition- and block-specific recalibration | RW + recalibration | 5 | LAME/BMS EP |

**Comparison metric:** Laplace approximation to model evidence (LAME) fed into Bayesian model selection (random effects); exceedance probability (EP) and expected model frequency (EF).

**Fitting method:** individual-level-fit (parameters optimized per participant using fmincon with nLPP minimization)

**Fitted data:** self-report ratings (trial-by-trial social closeness ratings on continuous scale)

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

**fMRI model type:** model-based fMRI (parametric regressors) — trial type parametric modulator + second-level regression with individual omega parameter as covariate

**Analysis type:** whole-brain (FWE cluster-corrected at p<0.05 with cluster-forming threshold p<0.001 uncorrected)

**Contrasts:**

- PM trial type (pain > nonpain) during emotion rating phase: IFG/aIns, bilateral TPJ
- PM trial type during closeness rating phase: dmPFC, ventral striatum, dorsal striatum, IFG
- Treatment vs control PM contrast (emotion rating phase): no significant results
- Treatment vs control PM contrast (closeness rating phase): lateral PFC, precentral sulcus
- Regression of omega on treatment vs control PM (emotion rating phase): left IFG/aIns, bilateral STS/TPJ
- Regression of omega on treatment vs control PM (closeness rating phase): precuneus, SMG/AG, IFG
- Regression of omega on treatment vs control PM (feedback phase): supramarginal gyrus

**Key regions:** dStr, striatum, mPFC, dmPFC, TPJ, STS, AI, IFG

**Regions, atlas parcels of the reported peaks (LLM generated):** insula, STS, striatum, vmPFC, PCC/precuneus, dlPFC, TPJ

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Right IFG/aIns | 38 | 28 | -4 |
| Left TPJ | -52 | -52 | 20 |
| Right TPJ | 62 | -48 | 22 |
| Right occipital pole | 16 | -92 | 8 |
| Right dmPFC | 18 | 54 | 32 |
| Right ventral striatum | 8 | 12 | 4 |
| Right ventral striatum (2nd cluster) | 30 | 2 | -8 |
| IFG | 42 | 28 | -12 |
| Left IFG/aIns | -32 | 16 | 18 |
| Left STS/TPJ | -66 | -26 | 0 |
| Right STS/TPJ | 60 | -16 | 10 |
| Precuneus | -4 | -56 | 56 |
| Left SMG/AG | -52 | -52 | 44 |
| Left IFG | -38 | 40 | 0 |
| Left SMG | -56 | -28 | 32 |

## Study methodology, limitations and future directions

**Study design:** experiment (acquisition-extinction paradigm manipulating empathy-reinforcement rate (80% acquisition vs 20% extinction; treatment vs 50% control condition; empathy vs reciprocity context))

**Field of study:** Neuroscience

**Method:** fMRI (Study 1), behavioral (Study 2)

**Population:** healthy adults

**Sample size:** N=107 total recruited (all female); N=46 analyzed for fMRI study; N=27 analyzed for behavioral replication study; N=27 analyzed for reciprocity control study. Ages: fMRI 24.06 (SD=4.52), replication 22.89 (SD=3.36), reciprocity 23.07 (SD=3.35). 7 excluded total (5 fMRI, 1 replication, 1 reciprocity) due to lack of variance in ratings (4), falling asleep (2), technical problems (1).

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (preregistered on Open Science Framework: https://osf.io/yz9rq/registrations; design and confirmatory analyses)

**Role of modeling:** mediator / correlate (The recalibration parameter ω was estimated separately per condition/block and differed by social context (empathy vs reciprocity) and by acquisition vs extinction block, and learning rate correlated with trait empathic concern, so parameters tracked the reinforcement manipulation and explained closeness formation/maintenance.)

**Code / repository:** [http://mbb-team.github.io/VBA-toolbox/](http://mbb-team.github.io/VBA-toolbox/)

**Limitations (from the paper):**

- The present findings may not directly translate to male participants. Future studies are required to show if our results generalize to male participants"
- "for reciprocity, different parameters may be optimal with respect to the formation and stability of social closeness. That said, future studies should test the longevity of reciprocity-related social closeness using a paradigm optimized for reciprocity.

**Future directions (from the paper):**

- The present findings may not directly translate to male participants. Future studies are required to show if our results generalize to male participants.
- For reciprocity, different parameters may be optimal with respect to the formation and stability of social closeness
- future studies should test the longevity of reciprocity-related social closeness using a paradigm optimized for reciprocity.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params: MEDIUM — parameter mean fitted values not reported in main text, only in Extended Data figures
- omega individual values: MEDIUM — distribution shown in Extended Data Fig. 3-3 (not accessible)
- effect_size for some neural analyses: HIGH — directly reported with t-values and cluster sizes

## Task figure

![Task figure](../task_figures/ab0cb8b2ffd8b28e9.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `ab0cb8b2ffd8b28e9_s1` · [Open this study on the review website](../index.html#paper/saulin2024a)
