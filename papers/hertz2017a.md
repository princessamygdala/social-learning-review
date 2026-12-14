# Hertz et al. (2017), Study 1 of 2

**Neural computations underpinning the strategic management of influence in advice giving**

Hertz, U., Palminteri, S., Brunetti, S., Olesen, C., Frith, C. D., & Bahrami, B. (2017). Neural computations underpinning the strategic management of influence in advice giving. *Nature Communications*, 8, 2191. https://doi.org/10.1038/s41467-017-02314-5

2017 · peer-reviewed journal · [DOI: 10.1038/s41467-017-02314-5](https://doi.org/10.1038/s41467-017-02314-5)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Studies in this paper: Study 1 · [Study 2](hertz2017b.md)

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People giving advice manage their influence rather than simply reporting what they believe: being ignored while performing well pushed them to overstate their confidence. Social feedback about one's own standing therefore distorts the information that gets communicated, and this was most pronounced in those most concerned about negative evaluation.

**Research question (LLM generated):** How advisers change the advice they give once they learn how they are being ranked against a rival by the person they are advising.

**Study focus (LLM generated):** Strategic management of social influence in advice giving; learning one's relative merit and social appraisal (being chosen vs ignored)

**Task description:** In a three-sided game the participant was always one of two advisers competing to influence a client searching for a coin hidden in a black or white urn; on each trial they saw the client's appraisal, private probabilistic evidence, gave advice on a 10-level confidence scale (5W to 5B), then saw which adviser the client selected and the outcome. The client and rival adviser were computer algorithms following Bayarri and DeGroot assumptions.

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

**Agent constellation:** Group [medium confidence] (Three-sided advice-giving game: on each trial the participant-adviser is exposed to two other parties simultaneously (a rival adviser and a client) whose choices and confidence jointly determine the participant's payoff and future influence -- fitting Group (multiple others, no network/hierarchy structure) better than Dyadic-interactive. Note the rival adviser and client are algorithm-driven (governed by rules adapted from Bayarri & DeGroot / social rank theory) in Experiments 1-3 (online, lab, fMRI cohorts), and only genuinely live, human-controlled in Experiment 4 (16 triads of 3 human participants). This mixed automated/live-agent design should also be flagged per the review's criterion for social agents that are automated systems.)

**Topic (LLM generated):** Self in the social world; Mentalizing and social inference; Advice, instruction and communicated information; Social approval and self-esteem; Self-efficacy and ability beliefs; Belief and knowledge inference; Source credibility and expertise [medium confidence]

**Agent goal:**

- Prediction: Predicting whether the client will select the participant or the rival on the coming trial, and predicting the relative prognostic value of the two advisers' advice (relative merit prediction error).
- Inference: Inferring the client's appraisal of the participant (level of influence) from his choice of adviser, and inferring one's own unobservable merit relative to the rival adviser.
- Evaluation: Evaluating the prognostic value of one's own versus the rival's advice at the outcome stage (confidence x accuracy) and updating a running relative-merit variable from the resulting prediction error.
- Action / policy: Selecting a level on the 10-point confidence scale, i.e. how far to deviate above or below the probabilistic evidence, in order to acquire or protect influence over the client (competitive vs defensive strategy).

**Partner type:** artificial (Both the client and the rival adviser were computer algorithms following Bayarri and DeGroot assumptions; participants were told they were playing with other agents.)

**Setting:** lab

**Stimuli:** Grid of black and white squares (probability evidence), 10-level confidence scale, binary outcome (coin in black or white urn)

### Main results and effect sizes

- The main experiment (N = 120 across three platforms: 58 online, 29 in the lab, 32 in the scanner) cast every participant as one of two advisers competing for the attention of a client searching for a coin in a black or white urn, with the client and rival adviser controlled by algorithms adapted from Bayarri and DeGroot
- Advisers were systematically overconfident relative to the evidence they saw (advice deviance greater than zero, t(119) = 17.08, d = 1.56) and, critically, more so when the client had chosen to follow the rival than when they had been selected (paired t(119) = 3.1, P = 0.002, d = 0.28), which is the competitive rather than the defensive strategy predicted by social rank theory
- Six hierarchically nested models were fitted to advice deviance, and an Interaction model containing a bias term, a selection-by-client term, a relative-merit term and their interaction fit best; the bias parameter was positive across participants (0.67 +/- 0.05, t(119) = 13.1, d = 1.29) and the selection parameter negative (-0.07 +/- 0.02, t(119) = -3.2, P = 0.002, d = 0.28), confirming the competitive account at the group level
- Individual variation was substantial, with about a third of participants (38 of 120) showing a positive selection parameter and therefore a defensive strategy; among a subsample who completed the Fear of Negative Evaluation questionnaire (N = 69), higher FNE scores predicted the defensive strategy (R = 0.25, R2 = 0.06, P = 0.036), grounding the parameter in prior work on self-esteem and social rank
- Splitting trials by relative merit and selection revealed the interaction the model implied (relative merit F(1,358) = 14.4, P = 0.0002; selection F(1,358) = 8.1, P = 0.005; interaction F(1,358) = 17.95, P < 0.0001): advisers were most overconfident when they had reason to believe they had outperformed the rival and were nonetheless ignored, and only the Interaction model could reproduce this pattern in simulation
- In the scanned cohort (N = 32), right temporoparietal junction (51, -58, 35) responded more when the participant was ignored than chosen during evidence observation (F(1,94) = 11.4, P = 0.002), and the size of that effect correlated with individual FNE scores (N = 28, R = 0.65, R2 = 0.39, P = 0.0004), linking the neural signal to negative social self-perception
- Medial prefrontal cortex (-9, 56, 5) tracked trial-by-trial relative merit prediction errors at the outcome stage, while ventral striatum tracked them at the appraisal stage and also tracked switches in the client's choice of adviser during evidence observation, rising when the client switched toward the participant and falling when they switched away
- Region-of-interest time courses established the temporal order, with ventral striatal responses to relative merit prediction error reaching significance before responses to client selection switch, consistent with the sequence of events within a trial

**Effect sizes:**

- advice deviance greater than zero, t(119) = 17.08, d = 1.56; paired t(119) = 3.1, P = 0.002, d = 0.28; 0.67 +/- 0.05, t(119) = 13.1, d = 1.29; -0.07 +/- 0.02, t(119) = -3.2, P = 0.002, d = 0.28; R = 0.25, R2 = 0.06, P = 0.036; relative merit F(1,358) = 14.4, P = 0.0002; selection F(1,358) = 8.1, P = 0.005; interaction F(1,358) = 17.95, P < 0.0001; F(1,94) = 11.4, P = 0.002; N = 28, R = 0.65, R2 = 0.39, P = 0.0004

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (client) [social] |
| Source content | action/policy (client's choice of which adviser to follow) [social] |
| Target type | self (own influence status relative to client) [social] |
| Target content | state (mental state; social rank/influence level) [social] |

## Algorithmic level

**Winning model:** 'Interaction' model of advice deviance: advice deviance predicted by a bias term, current selection by client (ignored/chosen), relative merit accumulated across trials with learning rate gamma, and a relative merit x selection interaction parameter; selected over mixture, relative-merit-only, selection-only and bias-only models by a complexity-penalized likelihood criterion, with individual-level parameter estimation by MCMC integration of the marginal distribution.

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

**Key regions:** mPFC, TPJ, AI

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

**Study design:** experiment (selection by client (ignored vs chosen) x relative merit; evidence reliability in advice-giving game)

**Field of study:** Neuroscience

**Method:** fMRI (scanner cohort, N=32), behavioral (online N=58, lab N=29, fully interactive N=32 advisers)

**Population:** healthy adults

**Sample size:** N = 119 analyzed across three cohorts of the same task: online MTurk N = 58 of 60 (31 male aged 33.7 +/- 9.6, 27 female aged 36 +/- 8.5; 130 trials); lab N = 29 of 30 (13 male aged 26.5 +/- 6, 16 female aged 26.2 +/- 6; 4 blocks x 60 trials); fMRI N = 32 of 34 (18 male aged 24.7 +/- 6.6, 14 female aged 23.78 +/- 4.6; 130 trials). A 20-participant pilot preceded the study; FNE questionnaires available for 28 of the fMRI participants.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Relative-merit prediction error was tracked in mPFC/VS and selection-by-client in rTPJ; the beta_Selection strategy parameter correlated with Fear of Negative Evaluation scores and with rTPJ response to being ignored.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors note the importance of individual differences in social self-perception on strategic social behaviour
- they acknowledge the task involves virtual confederates for the main experiments and that the fully interactive experiment was needed to confirm ecological validity
- they note that the FNE questionnaire was administered 6 months post-experiment to avoid interference.

**Future directions (from the paper):**

- framework should aid research on social basis of mental health disorders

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

Study ID `a66f741ba53ddd6f0_s1` · [Open this study on the review website](../index.html#paper/hertz2017a)
