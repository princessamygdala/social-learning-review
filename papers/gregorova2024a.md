# Gregorova et al. (2024)

**Young individuals with Borderline Personality Disorder do not learn they are liked and show altered self-esteem reactivity to social feedback**

Gregorova, K., Waltmann, M., Will, G.-J., Mittermeier, S., Kittel-Schneider, S., Bertsch, K., Romanos, M., Bürger, A., Deserno, L., & Reiter, A. M. F. (2024). Young individuals with Borderline Personality Disorder do not learn they are liked and show altered self-esteem reactivity to social feedback. *PsyArXiv*. https://osf.io/jpr3h/overview

2024 · preprint · [code/repository](https://osf.io/jpr3h/overview)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: preprint, code available, online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Participants with borderline symptoms expected less approval to begin with, learned less from approval by well-disposed raters and more from their disapproval, and consequently stayed slower to work out who actually liked them. Their self-esteem was moved most by unexpected approval from critical raters, which suggests that unstable self-esteem follows from how social feedback is weighted rather than from an inability to learn.

**Research question (LLM generated):** Whether borderline personality symptoms in young people change how peer approval is learned from and how that feedback moves momentary self-esteem.

**Study focus (LLM generated):** Social feedback learning and self-esteem updating in Borderline Personality Disorder; how social prediction errors from peer evaluations (Likes/Dislikes) shape expectations of being liked and momentary self-esteem in adolescents/young adults with BPD symptoms.

**Task description:** In a simulated social media task, participants predicted whether each of 192 color-coded peer raters (varying in benevolence and feedback uncertainty) would Like or Dislike their profile, received feedback, and repeatedly rated their momentary self-esteem on a 0-100 scale.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (peers); social feedback (Likes/Dislikes) on one's social media profile |
| Target (learns about) | Self; own expectations of being liked and momentary self-esteem |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | Q0_benevolent-certain, Q0_benevolent-uncertain, Q0_critical-certain, Q0_critical-uncertain, alpha_Likes_benevolent, alpha_Dislikes_benevolent, alpha_Likes_critical, alpha_Dislikes_critical |
| Y, fit to | choice behavior (binary predictions of Like vs. Dislike) |

## Computational level

**Players:** Single agent (participant), multi-target (192 simulated peer raters; 4 rater types)

**Agent constellation:** Group (Participant is exposed to 192 simulated peer raters (grouped into 4 color-coded types by benevolence/uncertainty) giving Like/Dislike feedback; multiple simultaneous social sources with no explicit network/graph or hierarchy structure, so Group fits best.)

**Topic (LLM generated):** Self in the social world; Advice, instruction and communicated information; Social approval and self-esteem; Evaluative feedback from an agent

**Agent goal:**

- Prediction: Predicting on each trial whether the named rater (cued by color type) would Like or Dislike the participant's profile.
- Evaluation: Updating momentary self-esteem ('How good do you feel about yourself right now?', 0-100) in response to trial-wise social prediction errors from Likes and Dislikes.

**Partner type:** artificial (192 named avatar 'raters' in four benevolence/uncertainty types; participants believed these were real peers who had rated their profile, but all Likes and Dislikes were pre-determined by the experimental design (participants were debriefed immediately afterwards).)

**Setting:** lab

**Stimuli:** Social media-style profiles (photo + personal questions), color-coded avatar raters, thumbs-up/thumbs-down feedback, continuous self-esteem slider

**Keywords:** Borderline Personality Disorder, Youth, Self-esteem, Social Feedback, Social Learning, Computational Psychiatry

### Main results and effect sizes

- Main Results:
- BPD predicted being liked significantly less than NCC overall (FE = -0.58, SE = 0.21)
- Group x rater benevolence interaction on predictions of being liked (FE = -0.46, SE = 0.04)
- BPD showed reduced learning to discriminate benevolent from critical raters over trials (3-way interaction benevolence x trials x group: FE = -0.12, SE = 0.05)
- BPD showed increased prediction switching after correctly predicting a Like (3-way interaction: FE = 0.25, SE = 0.04)
- Lower initial expectations (Q0) in BPD for benevolent-uncertain raters (corrected p < 0.001)
- Reduced learning from Likes from benevolent raters in BPD ($\alpha_{Likes\_benevolent}$: corrected p = 0.003; group estimate = -1.03, SE = 0.29)
- Increased learning from Dislikes from benevolent raters in BPD ($\alpha_{Dislikes\_benevolent}$: corrected p = 0.008; group estimate = 0.77, SE = 0.25)
- SPE x rater benevolence x group interaction on self-esteem (FE = -0.83, SE = 0.26)
- BPD self-esteem increased more to unexpected Likes from critical raters
- NCC self-esteem decreased more to unexpected Dislikes from benevolent raters
- Maternal adversity correlated with self-esteem reactivity to Likes from critical raters within BPD (r = 0.661)
- $\alpha_{Likes\_benevolent}$ negatively correlated with psychoticism in BPD (Spearman r = -0.357)

**Effect sizes:**

- Main Results:
- BPD predicted being liked significantly less than NCC overall (FE = -0.58, SE = 0.21)
- Group x rater benevolence interaction on predictions of being liked (FE = -0.46, SE = 0.04)
- BPD showed reduced learning to discriminate benevolent from critical raters over trials (3-way interaction benevolence x trials x group: FE = -0.12, SE = 0.05)
- BPD showed increased prediction switching after correctly predicting a Like (3-way interaction: FE = 0.25, SE = 0.04)
- Lower initial expectations (Q0) in BPD for benevolent-uncertain raters (corrected p < 0.001)
- Reduced learning from Likes from benevolent raters in BPD ($\alpha_{Likes\_benevolent}$: corrected p = 0.003; group estimate = -1.03, SE = 0.29)
- Increased learning from Dislikes from benevolent raters in BPD ($\alpha_{Dislikes\_benevolent}$: corrected p = 0.008; group estimate = 0.77, SE = 0.25)
- SPE x rater benevolence x group interaction on self-esteem (FE = -0.83, SE = 0.26)
- BPD self-esteem increased more to unexpected Likes from critical raters
- NCC self-esteem decreased more to unexpected Dislikes from benevolent raters
- Maternal adversity correlated with self-esteem reactivity to Likes from critical raters within BPD (r = 0.661)
- $\alpha_{Likes\_benevolent}$ negatively correlated with psychoticism in BPD (Spearman r = -0.357)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (peers / raters) [social] |
| Source content | outcome (Like or Dislike feedback on one's social media profile) [social] |
| Target type | self [social] |
| Target content | state (mental state; self-esteem / expectations of being liked) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner with direct mapping (no free $\beta$), 4 Q0 (one per rater type), 4 $\alpha$s (2x2: benevolent/critical x Likes/Dislikes). Formula: $Q_{t+1} = Q_t + \alpha \times SPE$, where \$SPE = outcome - Q_t\$. Choice probability = \$Q_t\$ (direct mapping).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- MEDIUM — only group difference estimates reported on logit-transformed scale; raw mean fitted values per group not provided

**Update rule (LLM generated):**

```text
SPE = outcome − Q; Q_{t+1} = Q_t + α × SPE (SI-Methods 7 'Computational modeling of expectations to be liked'; winning model 12 has α_Likes_benevolent, α_Dislikes_benevolent, α_Likes_critical, α_Dislikes_critical and four Q_0)
```

**Social term (LLM generated):**

```text
SPE = outcome − Q, where outcome is the Like/Dislike feedback from the rater and Q the expectation of being liked (SI-Methods 7); the social variable is the feedback itself, entering as the prediction-error target
```

**Social parameter(s):** $\alpha_{Likes\_benevolent}$ and $\alpha_{Dislikes\_benevolent}$ — learning rates capturing asymmetric updating from social feedback (Likes vs. Dislikes) specifically from benevolent peer raters, which showed significant BPD vs. NCC group differences. Also $Q_{0, benevolent\_uncertain}$ — initial expectation of being liked by benevolent-uncertain raters, significantly lower in BPD.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: 1 alpha, beta free | RW | 6 | Exceedance prob = 0.000 |
| Model 2: 2 alpha (Like/Dislike), beta free | RW | 7 | Exceedance prob = 0.000 |
| Model 3: 4 alpha (per rater type), beta free | RW | 9 | Exceedance prob = 0.000 |
| Model 4: 8 alpha (rater type x valence), beta free | RW | 13 | Exceedance prob = 0.000 |
| Model 5: 2 alpha (benevolent/critical), beta free | RW | 7 | Exceedance prob = 0.000 |
| Model 6: 4 alpha (benev/crit x Like/Dislike), beta free | RW | 9 | Exceedance prob = 0.000 |
| Model 7: 1 alpha, beta implicit | RW | 5 | Exceedance prob = 0.000 |
| Model 8: 2 alpha (Like/Dislike), beta implicit | RW | 6 | Exceedance prob = 0.000 |
| Model 9: 4 alpha (per rater type), beta implicit | RW | 8 | Exceedance prob = 0.000 |
| Model 10: 8 alpha (rater type x valence), beta implicit | RW | 12 | Exceedance prob = 0.000 |
| Model 11: 2 alpha (benevolent/critical), beta implicit | RW | 6 | Exceedance prob = 0.000 |
| Model 12 (WINNING): 4 alpha (benev/crit x Like/Dislike), beta implicit | RW | 8 | Exceedance prob = 1.000, freq = 47.37% |

**Comparison metric:** Random-effects Bayesian model selection (CBM Toolbox); exceedance probability and protected exceedance probability

**Fitting method:** individual-level-fit (hierarchical Bayesian MAP estimation via CBM Toolbox)

**Fitted data:** choice behavior (binary predictions of Like vs. Dislike)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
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

**Study design:** mixed (rater benevolence (benevolent vs critical) and feedback uncertainty (certain vs uncertain), within-task 2x2, crossed with clinical group (BPD vs non-clinical controls))

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral / online

**Population:** mixed (13–25)

**Sample size:** N = 122 (55 BPD, 67 NCC); ages 13-25 (BPD mean = 18.40, SD = 2.47; NCC mean = 18.55, SD = 2.69); predominantly female (50 women + 4 transgender men + 1 man in BPD; 64 women + 2 men in NCC). MOPS data missing for n = 28; BSCL data missing for n = 5.

**Publication type:** preprint

**Preregistered:** LOW — no mention of preregistration found in paper

**Role of modeling:** outcome / biomarker (Model parameters were compared between BPD and NCC groups: BPD showed lower learning rates for Likes and higher learning rates for Dislikes from benevolent raters, and lower initial expectations of being liked, than NCC.)

**Code / repository:** [https://osf.io/jpr3h/overview](https://osf.io/jpr3h/overview)

**Limitations (from the paper):**

- The cross-sectional design of the study and the retrospective assessment of family adversity do not allow for inference regarding the developmental pathways from early family experiences to current self-esteem reactivity"
- "our experimental task remains an artificial setting that might not fully capture the complexity of real-life social interactions, even though we recently demonstrated that self-esteem dynamics in this task are associated with real-word self-esteem dynamics in young individuals

**Future directions (from the paper):**

- This highlights the need for future research to explore not just reactions to rejection, but also how BPD form expectations in potentially supportive environments.
- The cross-sectional design and the retrospective assessment of family adversity do not allow for inference regarding the developmental pathways from early family experiences to current self-esteem reactivity.
- Our experimental task remains an artificial setting that might not fully capture the complexity of real-life social interactions.
- These results point to therapeutic goals of strengthening trust in supportive feedback and reducing overreactivity to approval from critical others, offering potential targets for therapeutic intervention.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

---

Study ID `a019a3130cd2a8cbe_s1` · [Open this study on the review website](../index.html#paper/gregorova2024a)
