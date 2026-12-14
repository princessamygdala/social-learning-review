# Hertz et al. (2017), Study 2 of 2

**Neural computations underpinning the strategic management of influence in advice giving**

Hertz, U., Palminteri, S., Brunetti, S., Olesen, C., Frith, C. D., & Bahrami, B. (2017). Neural computations underpinning the strategic management of influence in advice giving. *Nature Communications*, 8, 2191. https://doi.org/10.1038/s41467-017-02314-5

2017 · peer-reviewed journal · [DOI: 10.1038/s41467-017-02314-5](https://doi.org/10.1038/s41467-017-02314-5)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: [Study 1](hertz2017a.md) · Study 2

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The pattern replicated in a fully live three-person interaction, so it is not an artifact of interacting with scripted algorithms. This lends weight to the claim that competition for influence shapes advice in real social settings and not only in controlled approximations of them.

**Research question (LLM generated):** Whether advisers show the same strategic distortion when all parties in the interaction are real people acting freely.

**Study focus (LLM generated):** Strategic advice giving in a fully live three-person interaction (validity/generality test of the algorithm-driven paradigm)

**Task description:** Participants arrived in groups of three, were randomly assigned to the roles of two advisers and one client, and played the same 130-trial advice-giving game on computers in separate cubicles connected over the internet, with no agent's behavior under experimenter control. Trial pace was determined by the real interaction: advisers waited for the client to choose and the client waited for both advisers to state their confidence.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (client's selection of adviser; rival adviser's advice outcomes). Source: social other (client) and social other (rival). |
| Target (learns about) | Self (own influence/social rank relative to client); other (relative merit vs. rival adviser). Target: social self and social other. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | Bias, γ (relative-merit learning rate), β_Selection, β_Merit, β_Interaction |
| θ, social parameter | Bias |
| Y, fit to | choice behavior (advice confidence deviance from probabilistic evidence) |

## Computational level

**Players:** Single agent (participant as adviser), multi-target (1 virtual client; 1 virtual rival adviser). In experiment 4: multi-agent (triad of 3 human participants: 2 advisers + 1 client).

**Agent constellation:** Group

**Topic (LLM generated):** Self in the social world; Mentalizing and social inference; Advice, instruction and communicated information; Social approval and self-esteem; Self-efficacy and ability beliefs; Belief and knowledge inference; Source credibility and expertise [medium confidence]

**Agent goal:**

- Prediction: Predicting whether the human client will select the participant or the other human adviser on the coming trial.
- Inference: Inferring the live client's appraisal of the participant from his adviser choices, and one's own merit relative to the live rival adviser.
- Evaluation: Evaluating own versus rival prognostic value (confidence x accuracy) at the outcome stage to update relative merit.
- Action / policy: Choosing a confidence level for the advice on each trial so as to regain or protect influence over the client.

**Partner type:** human (Three real participants per session, randomly assigned to two adviser roles and one client role, playing over the internet from three adjacent cubicles; no agent's behavior was under experimenter control.)

**Setting:** lab

**Stimuli:** Grid of black and white squares (probability evidence), 10-level confidence scale, binary outcome (coin in black or white urn)

### Main results and effect sizes

- The fully interactive experiment removed all algorithmic agents, having three human participants in separate cubicles play the roles of client and two advisers over the internet, to confirm that the behavioral pattern was not a response to the specific way the algorithms controlled the client and rival
- Nineteen triplets took part (57 participants); three were excluded, two in which the advisers used only the highest confidence levels and one in which the client chose a single adviser throughout, leaving 32 advisers in the analysis
- The main result replicated: advice deviance was highest when the adviser was ignored despite a positive relative merit (interaction F(1,96) = 5.05, P = 0.03; main effect of relative merit F(1,96) = 4.43, P = 0.04)
- Live clients behaved comparably to the algorithmic client, with no discrepancy in the proportion of trials on which the first adviser was chosen (paired t(15) = 1.45, P = 0.17)
- Pooling all four cohorts with agent type (live or virtual) as a factor, there was no effect of agent type in any main effect or interaction, while relative merit (F(1,442) = 15.85, P = 0.0001), selection by client (F(1,442) = 6.17, P = 0.014) and their interaction (F(1,442) = 9.28, P = 0.002) all held
- This is the paper's ecological validity check: the strategic management of influence generalizes from a scripted social environment to a genuinely interactive one

**Effect sizes:**

- interaction F(1,96) = 5.05, P = 0.03; main effect of relative merit F(1,96) = 4.43, P = 0.04; paired t(15) = 1.45, P = 0.17; F(1,442) = 15.85, P = 0.0001; F(1,442) = 6.17, P = 0.014; F(1,442) = 9.28, P = 0.002

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (client) [social] |
| Source content | action/policy (client's choice of which adviser to follow) [social] |
| Target type | self (own influence status relative to client) [social] |
| Target content | state (mental state; social rank/influence level) [social] |

## Algorithmic level

**Winning model:** Same 'Interaction' model of advice deviance, with the identical fitting procedure and estimation of relative merit and selection-by-client effects; the results replicated the main effect from the virtual-agent cohorts (advice deviance highest when the adviser was ignored despite positive relative merit).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (for relative merit tracking) combined with linear behavioral policy model

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- Bias (intercept / trait overconfidence): mean ± SEM = 0.67 ± 0.05 [S]
- γ (learning rate for relative merit updating) [S]
- β_Selection (weight of client selection on advice deviance): mean ± SEM = −0.07 ± 0.02 [S]
- β_Merit (weight of sign of relative merit on advice deviance) [S]
- β_Interaction (weight of selection × relative merit interaction on advice deviance) [S]  Note: All parameters are social as they govern social influence strategy. Mean fitted values for γ, β_Merit, and β_Interaction are reported in Supplementary Table 1, which is not accessible.

**Update rule (LLM generated):**

```text
RelativeMerit(t+1) = RelativeMerit(t) + γ · RelativeMeritPE(t), with RelativeMeritPE(t) = ΔPrognosticValue(t) − RelativeMerit(t) (Results, 'Computational model of advice giving', eqs. 2 and 3; γ = learning rate of change to relative merit)
```

**Social term (LLM generated):**

```text
ΔPrognosticValue(t) = Confidence_Participant(t) · Accuracy_Participant(t) − Confidence_Rival(t) · Accuracy_Rival(t) (eq. 1); AdviceDeviance_Interaction(t) = Bias + β_Selection · Selection(t) + β_Merit · sign(RelativeMerit(t)) + β_Interaction · Selection(t) · sign(RelativeMerit(t)) (eq. 4)
```

**Social parameter(s):** β_Selection [S] — governs how client's selection (ignored vs. chosen) modulates advice confidence deviance (negative = competitive strategy; positive = defensive strategy). γ [S] — learning rate for accumulating relative merit from social comparison with rival adviser.

**Social parameter, fitted value:** Bias = 0.67 (SD = 0.05)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Bias Model | linear regression | 1 | DIC |
| Client Model | linear regression + bias | 2 | DIC |
| Merit Model | RW + linear regression | 3 | DIC |
| Mixed Model | RW + linear regression | 4 | DIC |
| Interaction Model | RW + linear regression | 5 | DIC |
| Amplitude Model | RW + linear regression (sign + magnitude) | 5 | DIC |

**Comparison metric:** DIC (Deviance Information Criterion; Markov Chain Monte Carlo fitting with marginal parameter integration)

**Fitting method:** individual-level-fit (MCMC parameter estimation for each participant individually, using marginal distribution integration)

**Fitted data:** choice behavior (advice confidence deviance from probabilistic evidence)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors) + univariate GLM (2×2 factorial: selection by client × relative merit)

**Analysis type:** both (whole-brain parametric modulation analysis + ROI time-course analysis using NeuroSynth-defined VS spheres and mPFC peak)

**Contrasts:**

- Selection by client: Ignored > Chosen at evidence stage (rTPJ)
- Client selection switch (parametric modulator) at evidence stage (VS)
- Relative merit PE (parametric modulator) at outcome stage (mPFC)
- Relative merit PE (parametric modulator) at appraisal stage (VS)

**Key regions:** Selection by client (ignored > chosen) in rTPJ; client selection switches in VS; relative merit PE in mPFC at outcome and VS at appraisal. Individual differences in rTPJ selection response correlated with FNE score.

**Regions, atlas parcels of the reported peaks (LLM generated):** TPJ, dmPFC, striatum

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| rTPJ (selection by client, ignored > chosen) | 51 | −58 | 35 |
| mPFC (relative merit PE, outcome stage) | −9 | 56 | 5 |
| Left VS ROI (NeuroSynth-defined) | −12 | 8 | −8 |
| Right VS ROI (NeuroSynth-defined) | 10 | 6 | −8 |
| Right VS (NeuroSynth, time course extraction) | 18 | 8 | −10 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI / online / behavioral

**Population:** healthy adults

**Sample size:** 19 triplets recruited (57 participants; 24 male aged 25.2 +/- 4.76, 33 female aged 21.2 +/- 2.25); 3 triplets excluded (two in which advisers used only the highest confidence levels, one in which the client always chose the same adviser), leaving 16 triplets and 32 advisers analyzed

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors note the importance of individual differences in social self-perception on strategic social behaviour
- they acknowledge the task involves virtual confederates for the main experiments and that the fully interactive experiment was needed to confirm ecological validity
- they note that the FNE questionnaire was administered 6 months post-experiment to avoid interference.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source |
| Neural | dedicated |

## Fields flagged low or medium confidence

- model_params (γ, β_Merit, β_Interaction mean values): MEDIUM confidence — reported in Supplementary Table 1 which is not accessible; only β_Selection and Bias means given in main text
- coordinates_peak (VS whole-brain activations): MEDIUM confidence — exact peak coordinates for VS whole-brain results referenced to Supplementary Tables 3 and 5, not accessible
- wc_guidelines Rule 8: MEDIUM confidence — simulation-based validation described but not a standard posterior predictive check

---

Study ID `a66f741ba53ddd6f0_s2` · [Open this study on the review website](../index.html#paper/hertz2017b)
