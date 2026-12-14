# Cooper et al. (2014)

**The role of the posterior temporal and medial prefrontal cortices in mediating learning from romantic interest and rejection**

Cooper, J. C., Dunne, S., Furey, T., & O'Doherty, J. P. (2014). The role of the posterior temporal and medial prefrontal cortices in mediating learning from romantic interest and rejection. *Cerebral Cortex*, *24*(9), 2502–2511. https://doi.org/10.1093/cercor/bht102

2014 · peer-reviewed journal · [DOI: 10.1093/cercor/bht102](https://doi.org/10.1093/cercor/bht102)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Learning from acceptance and rejection separates into revising a general sense of one's own desirability and revising expectations about a particular person, and different neural signals track the two. Real social feedback with genuine personal stakes can be treated within the same learning framework used for reward.

**Research question (LLM generated):** How people update beliefs about their own desirability and about specific partners when they learn who accepted them after a speed-dating event.

**Study focus (LLM generated):** Social approval learning / romantic interest learning — learning about one's own desirability from romantic expressions of interest and rejection, and updating beliefs about partners.

**Task description:** Participants attended speed-dating events where they met ~20 opposite-sex partners for 5-minute conversations and made yes/no decisions about seeing each partner again. In a subsequent fMRI session (1–3 days later), participants viewed each partner's photo and learned for the first time whether that partner said yes or no to them, then rated their happiness with the outcome.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (speed-dating partners); romantic acceptance/rejection decisions (yes/no outcomes) |
| Target (learns about) | Self (own romantic desirability); other (partner's feelings/beliefs about participant) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β1 (intercept), β2 (partner decision), β3 (participant decision), β4 (match), β5 (trial), β6 (\|δ\|) |
| θ, social parameter | α |
| Y, fit to | response times (square-root-transformed reaction times for happiness ratings) |

## Computational level

**Players:** Single agent (scanned participant), multi-target (~51 speed-dating partners across 3 events)

**Agent constellation:** Dyadic-interactive [medium confidence] (Each speed-dating encounter is a genuine live one-on-one (dyadic) interaction (5-min face-to-face conversation) in which both parties independently decide whether they want to see the other again, i.e., a mutual, two-way exchange, so coded as Dyadic-interactive rather than Dyadic-observation. The study samples ~51 such dyadic pairings sequentially across 3 events (not simultaneous group exposure and not a chain/network), which is the judgment-call aspect of this coding.)

**Topic (LLM generated):** Self in the social world; Mentalizing and social inference; Social approval and self-esteem; Belief and knowledge inference

**Agent goal:**

- Prediction: Predicting, for each partner met, the likelihood that this partner will say yes to seeing the participant again (rated 1-9 immediately after each date).
- Inference: Inferring each partner's feelings and intentions toward the participant from the yes/no decision, particularly when that decision mismatched the participant's own decision about them.
- Evaluation: Updating a running estimate of one's own romantic desirability from the sequence of partners' accept/reject decisions, and evaluating how happy each outcome makes the participant.

**Partner type:** human (Real opposite-sex student participants met face to face in 5-minute dates; matched pairs genuinely received each other's contact details afterwards.)

**Setting:** lab

**Stimuli:** Photographs of real speed-dating partners, yes/no decision feedback, happiness rating scale

**Keywords:** posterior superior temporal sulcus, rostromedial prefrontal cortex, social cognition, speed-dating, ventromedial prefrontal cortex

### Main results and effect sizes

- Main Results:
- pSTS activated for mismatched vs. matched decisions (violations of partner-specific expectations; peak Z = 4.33)
- RMPFC correlated with unsigned prediction errors from RL model of own desirability (peak Z = 4.60)
- VMPFC activation greater for Match > Unrequited outcomes (peak Z = 5.56)
- VMPFC activation for Match outcomes predicted desire for future contact with that partner (t(648) = 4.97, p < .001), even controlling for happiness and excitement ratings (t(644) = 2.12, p = .02)
- Rostral ACC activated for Rejection > Disinterest (peak Z = 4.25)
- RL learning term significantly improved behavioral model fit (χ²(4) = 17.18, p = 0.002; learning rate α = 0.22)
- Happiness interaction: participants much happier when decisions matched (t(1922) = 10.85, p < .001)

**Effect sizes:**

- RL model learning rate: α = 0.22
- Whole-brain activations reported as peak Z-scores (see coordinates below); no Cohen's d or r² reported for primary imaging contrasts
- VMPFC ROI: desire-for-contact prediction t(648) = 4.97; controlling for happiness/excitement t(644) = 2.12

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (speed-dating partners) [social] |
| Source content | outcomes (yes/no romantic decisions) [social] |
| Target type | self [social] |
| Target content | state (mental state; self-perceived desirability) [social] |

## Algorithmic level

**Winning model:** Rescorla–Wagner (1 α; prediction error δ fit to absolute RT)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α (learning rate): mean fitted value = 0.22 [S] — governs update of expected probability of receiving "yes" from partners
- β₁ (intercept)
- β₂ (partner decision)
- β₃ (participant decision)
- β₄ (match interaction)
- β₅ (trial number)
- β₆ (absolute prediction error magnitude)

**Update rule (LLM generated):**

```text
Prob^Yes_{t+1} = Prob^Yes_t + [α · (PartnerDec_t − Prob^Yes_t)] (Materials and methods, 'Reinforcement learning model'; PartnerDec_t = 1 for yes, 0 for no; Prob^Yes initialized at 0.5)
```

**Social term (LLM generated):**

```text
δ_t = PartnerDec_t − Prob^Yes_t (prediction error on the partner's yes/no decision); α estimated by regressing reaction time on it: Sqrt(RT) = β_1 + β_2 · PartnerDec_t + β_3 · ParticipantDec_t + β_4 · Match_t + β_5 · Trial_t + β_6 · abs(δ_t) (Materials and methods, behavioral RL model)
```

**Social parameter(s):** α (learning rate) — rate at which participants update their expectation of being romantically accepted based on partners' decisions; δ (prediction error) — surprise signal about romantic desirability computed from partner yes/no decisions vs. expected acceptance probability

**Social parameter, fitted value:** α = 0.22

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full RL model (RW with PE term) | Rescorla-Wagner | 7 | likelihood-ratio test |
| Reduced model (no learning/PE term) | linear regression | 4 | likelihood-ratio test |

**Comparison metric:** Likelihood-ratio test (χ²(4) = 17.18, p = 0.002, comparing full RL model with reduced model without learning term)

**Fitting method:** individual-level-fit (hierarchical/mixed-effects model with fixed and random effects estimated via MLE using fminsearch)

**Fitted data:** response times (square-root-transformed reaction times for happiness ratings)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Partial |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) — GLM with trial-by-trial RL-derived prediction errors as parametric modulators

**Analysis type:** whole-brain (voxelwise P < 0.001 with FWE-corrected cluster extent; one ROI analysis for VMPFC desire-for-contact correlation)

**Contrasts:**

- Yes > No (Match + Unrequited > Rejection + Disinterest): large network including VMPFC, ventral striatum, medial parietal, pSTS/TPJ, DLPFC
- Mismatched > Matched (Rejection + Unrequited > Match + Disinterest): left pSTS, left VLPFC
- Unsigned prediction error (RL model): RMPFC
- Match > Unrequited: posterior cingulate, VMPFC, medial temporal cortex, DLPFC, dorsal caudate
- Rejection > Disinterest: rostral ACC
- Anticipation: Yes partners > No partners (face phase): lateral occipital, anterior insula, ventral striatum, VMPFC, premotor cortex
- No partners > Yes partners (face phase): right TPJ

**Key regions:** VS, striatum, vmPFC, mPFC, ACC, rACC, STS, insula, AI

**Regions, atlas parcels of the reported peaks (LLM generated):** dlPFC, TPJ, ACC, striatum, STS, vmPFC, dmPFC, PCC/precuneus, hippocampus, insula

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Dorsolateral PFC | -21 | 26 | 53 |
| Lateral parietal/temporoparietal cortex | -45 | -70 | 28 |
| Ventromedial PFC | -3 | 38 | 15 |
| Posterior middle temporal gyrus | -54 | -49 | -7 |
| Medial parietal cortex | -18 | -19 | 57 |
| Rostral medial PFC | -15 | 65 | 17 |
| Ventral striatum | 9 | 14 | -4 |
| Lateral occipitotemporal junction | 43 | -61 | -15 |
| Lateral cerebellum | -42 | -64 | -25 |
| Rostral anterior cingulate | 6 | 29 | 14 |
| Medial cerebellum | 6 | -58 | -18 |
| Lateral cerebellum | 36 | -76 | -32 |
| Posterior superior temporal sulcus | -51 | -43 | 0 |
| Ventrolateral PFC | -36 | 20 | -18 |
| Rostromedial PFC | 9 | 53 | 25 |
| Posterior cingulate | -3 | -61 | 21 |
| Posterior cingulate | -3 | -34 | 39 |
| Ventromedial PFC | -3 | 44 | -15 |
| Medial temporal cortex | -33 | -49 | 0 |
| Medial temporal cortex | 33 | -34 | -4 |
| Dorsolateral PFC | -21 | 32 | 42 |
| Occipito-parietal junction | -33 | -70 | 35 |
| Dorsal caudate | 18 | -4 | 28 |
| Anterior cingulate | 12 | 41 | 14 |
| Lateral occipital cortex | -36 | -82 | 0 |
| Lateral occipital cortex | 39 | -79 | -14 |
| Anterior insula | 33 | 29 | 0 |
| Medial premotor cortex | 9 | 11 | 64 |
| Posterior parietal cortex | 24 | -46 | 46 |
| Ventral thalamus | -3 | -19 | 0 |
| Ventral striatum | -6 | 11 | -4 |
| Medial cerebellum | 6 | -43 | -43 |
| Medial cerebellum | -6 | -70 | -22 |
| VMPFC | -6 | 38 | -15 |
| Medial occipital cortex/posterior cingulate | -6 | -73 | 21 |
| Dorsolateral PFC | 48 | 8 | 18 |
| Dorsolateral PFC | 39 | -4 | 46 |
| Posterior cingulate | 9 | -34 | 42 |
| Right temporoparietal junction | 54 | -55 | 28 |

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (19–31)

**Sample size:** N = 151 total (38 scanned: 18 women, 20 men, ages 19–31, M = 21.47; 113 behavioral-only: 53 men, 60 women, ages 18–32, M = 20.45). fMRI analyses based on N = 38 (one female participant excluded from scanning results due to missing 2 events).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Unsigned RL prediction errors from a model of learned own-desirability correlated with RMPFC activation and slower reaction times; real speed-dating outcomes were naturalistic with no experimental manipulation.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Slower reaction times used as index of greater cognitive processing might also indicate avoidance motivation rather than surprise
- more focused study needed to disentangle negative emotion and increased cognitive processing
- the study is the first of its kind and further studies needed to extend findings.

**Future directions (from the paper):**

- Examining how this region's activation varies with individual differences in self-esteem could be a promising starting point for future research.
- An intriguing possibility for future study is how neural decision-making systems might directly trade off romantic rewards against other kinds of rewards, or particular costs in effort or time.
- More focused study will be needed to tease apart potential confounds between negative emotion and increased cognitive processing.
- Neuroimaging studies that utilize true face-to-face interactions as part of their design will play a major role in pushing our understanding forward.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | dedicated |

## Fields flagged low or medium confidence

- learning_mode target: MEDIUM — paper describes learning about both self-desirability and partner's feelings; both are captured but relative emphasis is ambiguous
- model_params (β values): LOW — individual β coefficients for the behavioral model are not all reported with fitted values; only α = 0.22 is reported
- effect_size: MEDIUM — primary imaging results reported as peak Z-scores from whole-brain maps; no standardized effect sizes (d, r²) for imaging contrasts
- coordinates (Table 1, some rows): MEDIUM — OCR artifacts in the .txt file garbled some table entries; coordinates extracted as best as possible from legible portions

---

Study ID `a6dd1e063ef951bf7_s1` · [Open this study on the review website](../index.html#paper/cooper2014a)
