# Flannery et al. (2026)

**Striatal Prediction Error Tracking Moderates the Influence of Social Exposure on Adolescent Substance Use Curiosity**

Flannery, J. S., Escalante, E. S., Ma, R., Lindquist, K. A., & Telzer, E. H. (2026). Striatal prediction error tracking moderates the influence of social exposure on adolescent substance use curiosity. Human Brain Mapping, 47(8), e70545. https://doi.org/10.1002/hbm.70545

2026 · peer-reviewed journal · [DOI: 10.1002/hbm.70545](https://doi.org/10.1002/hbm.70545)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: fMRI · neural, Children, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether individual differences in learning from positive and negative peer feedback, and in striatal prediction error tracking, are related to adolescents' substance use curiosity and moderate the link between household and friend-group substance use exposure and that curiosity.

**Study focus (LLM generated):** Social reinforcement learning from peer affective feedback (learning which adolescent faces are friendliest from smiles vs. scowls) in children and young adolescents, with striatal and anterior insula prediction error tracking related to substance use curiosity and to household and friend group substance use exposure

**Task description:** Participants completed the Finding Friendliness Task, an adapted probabilistic selection task, during fMRI: in a learning phase (60 trials; three fixed pairs of neutral adolescent faces shown 20 times each, 80/20, 70/30, 60/40 smile probabilities) they chose one face per trial and saw that adolescent smile (positive) or scowl (negative) according to predetermined probabilities, with instructions to pick the friendliest adolescent. In a test phase (72 trials) novel pairings of the faces were presented without feedback to assess approach of the friendliest face (A) and avoidance of the least friendly face (B).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other; affective social feedback (smile vs. scowl) from the chosen photographed peer |
| Target (learns about) | other; each peer's friendliness (expected probability of positive social feedback) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α+ (positive learning rate), α- (negative learning rate), β (softmax inverse temperature) |
| Y, fit to | choice behavior (trial-by-trial learning-phase choices); model-derived trial-wise PEs then used as fMRI parametric modulators |

## Computational level

**Players:** Single agent (participant), multi-target (six photographed adolescent peers presented as three fixed pairs; no live interaction)

**Agent constellation:** Individual

**Topic (LLM generated):** Affective, moral and prosocial learning; Mentalizing and social inference; Social approval as reinforcement; Social stimuli as reinforcers; Trait and impression learning

**Agent goal:**

- Prediction: Predicting whether the chosen adolescent will smile or scowl (expected probability of positive social feedback, Q value per face), with prediction errors on each feedback
- Inference: Inferring which adolescent in each pair is the friendliest (more likely to smile) from probabilistic feedback
- Action / policy: Selecting the friendlier face in each pair during learning and approaching A / avoiding B in novel test pairings without feedback

**Partner type:** artificial (Six neutral-face photographs of adolescents from the NIMH Child Emotional Faces Picture Set, each delivering smile or scowl feedback according to predetermined probabilities (80/20, 70/30, 60/40); no live counterpart)

**Setting:** lab

**Stimuli:** neutral adolescent face photographs from the NIMH Child Emotional Faces Picture Set (3 girls, 3 boys); feedback = smiling or scowling photograph of the chosen adolescent; no monetary outcomes

### Main results and effect sizes

- Twelve Q-learning variants compared; the asymmetric two-learning-rate Q-learning model with baseline softmax (no stickiness, no lapse) won (exceedance probability = 1.0, Bayesian omnibus risk = 0.001).
- Positive learning rate (alpha+ = 0.34 +/- 0.2) was lower than negative learning rate (alpha- = 0.56 +/- 0.2; t[251] = -11.9); learning rates were negatively correlated (r[252] = -0.38); higher beta correlated with lower alpha+ (r = -0.5) and alpha- (r = -0.3).
- Test-phase avoidance of B (70.1 +/- 19.8% correct) exceeded approach of A (60.5 +/- 23.2% correct; t[235] = -4.9); approach and avoid performance were unrelated (r = -0.05).
- Forward simulations from fitted parameters reproduced individual optimal-choice rates (overall r = 0.8; AB r = 0.8; CD r = 0.6; EF r = 0.3).
- Whole-brain PE tracking at feedback: positive PE signal in bilateral putamen, nucleus accumbens, vmPFC, paracentral gyrus, fusiform and occipital cortex; negative PE (worse than expected) signal in bilateral anterior insula, SMA, temporal poles, right STG and an epithalamic/habenula cluster.
- Stronger anterior insula tracking of worse-than-expected outcomes was associated with more optimal AB choices in the learning phase (r[236] = -0.2); striatal PE activity was not associated with learning- or test-phase performance.
- In the older subsample (n = 73), more household substance users (r[70] = -0.4) and higher substance use curiosity (r[70] = -0.3) were associated with weaker striatal tracking of better-than-expected outcomes; household use was also associated with stronger insula tracking of worse-than-expected outcomes (r[70] = -0.3); anterior vmPFC PE tracking was negatively related to curiosity (r[70] = -0.4).
- Multiple moderation: striatal PE activity (t = 3.0) and test-phase approach performance (t = 2.2) each moderated the association between friend group substance use and curiosity (model R-squared = 0.30); friend use predicted greater curiosity only among adolescents with strong striatal PE tracking (+1 SD, t = 3.2) or high approach learning (+1 SD, t = 2.6). The negative-feedback model (insula PE, avoidance) was not significant (R-squared = 0.07). Learning rates and task performance were not related to curiosity or exposure.

**Effect sizes:**

- Correlations: insula PE x AB optimal choice r = -0.2; household use x striatal PE r = -0.4; curiosity x striatal PE r = -0.3; household use x insula PE r = -0.3; curiosity x anterior vmPFC PE r = -0.4; alpha+ x alpha- r = -0.38; beta x alpha+ r = -0.5; beta x alpha- r = -0.3; simulated vs. observed accuracy r = 0.8 (overall). Moderation model R-squared = 0.30 (positive-feedback model), R-squared = 0.07 (negative-feedback model). Household e-cigarette use x e-cigarette curiosity r = 0.6; household cannabis use x cannabis curiosity r = 0.3; friend cannabis use x cannabis curiosity rho = 0.3. Age and sex effects on model fit: partial eta-squared = 0.016 and 0.02. Moderation and group comparisons otherwise reported as t and F statistics only.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (photographed adolescent peer whose face was chosen; six peers, three fixed pairs) [social] |
| Source content | outcome (affective social feedback: smiling vs. scowling picture of the chosen peer, delivered probabilistically) [social] |
| Target type | other (each of the six photographed peers) [social] |
| Target content | state (mental/dispositional state: expected friendliness of the peer, formalized as the expected probability of receiving a smile) [social] |

## Algorithmic level

**Winning model:** Asymmetric Q-learning (AsymBase): Q_i(t+1) = Q_i(t) + alpha+ [r_t - Q_i(t)] for positive feedback, Q_i(t+1) = Q_i(t) + alpha- [r_t - Q_i(t)] for negative feedback (Q initialized at 0.5; r = 1 smile, -1 scowl in the fMRI PE computation); softmax choice P(A, t) = exp(beta Q_A(t)) / (exp(beta Q_A(t)) + exp(beta Q_B(t))). Three parameters: alpha+, alpha-, beta.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Q-learning (Rescorla-Wagner delta rule with separate positive and negative learning rates, softmax choice)

**Class:** prediction error learning (valence-asymmetric value updating)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha+ (positive learning rate; updating of expected friendliness after a smile) [S], group mean 0.34 +/- 0.2; alpha- (negative learning rate; updating after a scowl) [S], group mean 0.56 +/- 0.2; beta (softmax inverse temperature), group mean not reported. Performance-optimal parameter profile from natural-neighbor surface: alpha+ ~ 0.29, alpha- ~ 0.79, beta ~ 15.2. Parameter counts for the non-winning variants are inferred from the described structure (stickiness and lapse add one parameter each).

**Update rule (LLM generated):**

```text
Q_i(t+1) = Q_i(t) + α+[r_t − Q_i(t)] (positive feedback); Q_i(t+1) = Q_i(t) + α−[r_t − Q_i(t)] (negative feedback); softmax P_A(t) = e^{β*Q_A(t)} / (e^{β*Q_A(t)} + e^{β*Q_B(t)}) (Supplemental Information, 'Q-Learning models', p. 3; equations are OMML objects inside the .docx and were read from the m:oMath nodes)
```

**Social term (LLM generated):**

```text
No separate social parameter: r_t is the peer's social feedback (smile = 1, scowl = −1) and Q_i is 'the Q value or expected friendliness of each adolescent'; 'α+ and α− ... reflect the degree to which social feedback affects subsequent Q values, or, in other words, how much expected friendliness is updated following feedback' (Supplement, 'Q-Learning models'). Fitted group means α+ = 0.34 ± 0.2, α− = 0.56 ± 0.2.
```

**Social parameter(s):** alpha+ and alpha-: learning rates for positive (smile) and negative (scowl) social feedback, i.e., how much expected peer friendliness is updated after approval vs. disapproval. No parameter is social-specific in form; the model is a standard asymmetric Q-learning model applied to social feedback.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| OneLR + baseline softmax | Q-learning, single learning rate | 2 | random-effects Bayesian model comparison on variational free energy (VBA_groupBMC): posterior model probability r and exceedance probability |
| OneLR + softmax with stickiness | Q-learning, single learning rate, choice perseveration | 3 | as above |
| OneLR + softmax with lapse | Q-learning, single learning rate, lapse rate | 3 | as above |
| OneLR + softmax with stickiness and lapse | Q-learning, single learning rate, stickiness and lapse | 4 | as above |
| AsymBase (WINNING): asymmetric alpha+/alpha- + baseline softmax | Q-learning, two learning rates | 3 | exceedance probability = 1.0; highest posterior model probability; BOR = 0.001 |
| Asym + softmax with stickiness | Q-learning, two learning rates, choice perseveration | 4 | as above |
| Asym + softmax with lapse | Q-learning, two learning rates, lapse rate | 4 | as above |
| Asym + softmax with stickiness and lapse | Q-learning, two learning rates, stickiness and lapse | 5 | as above |
| DoubleUpdate + baseline softmax (counterfactual update of unchosen option) | Q-learning, two learning rates, counterfactual updating | 3 (inferred; not stated) | as above |
| DoubleUpdate + softmax with stickiness | Q-learning, two learning rates, counterfactual updating, stickiness | 4 (inferred; not stated) | as above |
| DoubleUpdate + softmax with lapse | Q-learning, two learning rates, counterfactual updating, lapse | 4 (inferred; not stated) | as above |
| DoubleUpdate + softmax with stickiness and lapse | Q-learning, two learning rates, counterfactual updating, stickiness and lapse | 5 (inferred; not stated) | as above |

**Comparison metric:** Random-effects Bayesian model selection on variational free energy (approximate log model evidence) with VBA_groupBMC: posterior model probability, exceedance probability, Bayesian omnibus risk

**Fitting method:** individual-level-fit (variational Bayes / empirical Bayes in the VBA toolbox with a population-level prior; individual posterior mean parameters extracted)

**Fitted data:** choice behavior (trial-by-trial learning-phase choices); model-derived trial-wise PEs then used as fMRI parametric modulators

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

**fMRI model type:** model-based fMRI (parametric regressors): trial-wise prediction error as parametric modulator of the feedback regressor; group whole-brain 3dMEMA plus a priori atlas ROIs

**Analysis type:** both

**Contrasts:**

- Parametric modulation of feedback-phase activity by trial-wise PE (positive association = tracking better-than-expected outcomes
- negative association = tracking worse-than-expected outcomes), whole brain (Table S3)
- PE parametric modulation during positive feedback only and during negative feedback only, whole brain (Table S2)
- ROI: mean PE beta in bilateral striatum and bilateral anterior insula (Brainnetome atlas), correlated with task performance, curiosity and exposure
- used as moderators in PROCESS models
- Exploratory ROI: PE beta in three vmPFC spheres (9 mm) from a subjective-value meta-analysis

**Key regions:** Positive PE tracking in bilateral putamen and nucleus accumbens, vmPFC, paracentral gyrus, fusiform and occipital cortex; negative (worse-than-expected) PE tracking in bilateral anterior insula, SMA, temporal poles, right STG and habenula. Striatal PE tracking was weaker with higher curiosity and household use but moderated the friend-use to curiosity association; anterior insula negative PE tracking related to learning-phase accuracy and household use; anterior vmPFC PE tracking negatively related to curiosity.

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, dlPFC, TPJ, STS, dmPFC, amygdala, striatum, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Positive PE tracking, medial frontal/paracentral/occipital/left inferior parietal (bilateral) | -21 | -76 | 59 |
| Positive PE tracking, striatum/vmPFC/left middle frontal gyrus (bilateral) | -16 | 5 | -14 |
| Positive PE tracking, occipital gyrus (L) | -21 | -103 | 0 |
| Positive PE tracking, occipital gyrus (R) | 22 | -103 | 5 |
| Positive PE tracking, superior middle frontal gyrus (L) | -32 | 13 | 65 |
| Positive PE tracking, superior middle frontal gyrus (R) | 28 | 2 | 65 |
| Positive PE tracking, inferior temporal gyrus (L) | -59 | -62 | -11 |
| Positive PE tracking, superior temporal gyrus (R) | 68 | -11 | 11 |
| Positive PE tracking, cerebellar pyramis (R) | 44 | -68 | -43 |
| Positive PE tracking, postcentral/inferior parietal gyrus (R) | 46 | -38 | 62 |
| Positive PE tracking, posterior cingulate (R) | 3 | -44 | 5 |
| Positive PE tracking, superior temporal gyrus (L) | -67 | -17 | 11 |
| Positive PE tracking, cerebellar declive (L) | -48 | -76 | -30 |
| Positive PE tracking, inferior temporal gyrus (R) | 63 | -52 | -11 |
| Positive PE tracking, precuneus (R) | 44 | -73 | 40 |
| Positive PE tracking, cerebellar tonsil (L) | -29 | -36 | -43 |
| Positive PE tracking, superior frontal gyrus (R) | 19 | 72 | 0 |
| Positive PE tracking, postcentral gyrus (R) | 36 | -30 | 38 |
| Positive PE tracking, middle frontal gyrus (L) | -29 | 24 | 27 |
| Negative PE tracking (worse than expected), inferior frontal gyrus/superior temporal gyrus, anterior insula (R) | 30 | 13 | -22 |
| Negative PE tracking, inferior frontal gyrus/superior temporal gyrus, anterior insula (L) | -32 | 10 | -22 |
| Negative PE tracking, supplementary motor area (bilateral) | 11 | 10 | 73 |
| Negative PE tracking, middle temporal gyrus (R) | 49 | -33 | 0 |
| Negative PE tracking, superior middle frontal gyrus (L) | -2 | 56 | 30 |
| Negative PE tracking, precentral/superior frontal gyrus (R) | 52 | 5 | 54 |
| Negative PE tracking, habenular nuclei (bilateral) | 3 | -30 | 0 |
| Positive feedback, increasing PE, fusiform gyrus (L) | -40 | -54 | -22 |
| Positive feedback, increasing PE, fusiform gyrus (R) | 44 | -87 | -14 |
| Positive feedback, increasing PE, amygdala/subthalamus (R) | 17 | -3 | -14 |
| Positive feedback, increasing PE, amygdala/anterior insula (L) | -32 | 8 | -19 |
| Positive feedback, increasing PE, middle frontal gyrus (R) | 50 | 10 | 27 |
| Positive feedback, increasing PE, anterior insula (R) | 30 | 13 | -22 |
| Positive feedback, increasing PE, middle frontal gyrus (R) | 44 | 32 | 21 |
| Positive feedback, decreasing PE, postcentral gyrus (L) | -51 | -38 | 62 |
| Positive feedback, decreasing PE, precuneus/postcentral gyrus (bilateral) | 1 | -27 | 48 |
| Positive feedback, decreasing PE, postcentral gyrus (R) | 44 | -38 | 67 |
| Negative feedback, decreasing with worse-than-expected, superior frontal gyrus/occipital gyrus (R) | 22 | -22 | 78 |
| Negative feedback, decreasing with worse-than-expected, putamen (L) | -26 | 5 | 3 |
| Negative feedback, decreasing with worse-than-expected, cerebellum (L) | -53 | -62 | -33 |
| Negative feedback, decreasing with worse-than-expected, inferior temporal gyrus (R) | 46 | -46 | -25 |
| Negative feedback, increasing with worse-than-expected, amygdala (R) | 17 | -3 | -16 |
| Negative feedback, increasing with worse-than-expected, temporal pole (L) | -48 | 24 | -30 |
| Negative feedback, increasing with worse-than-expected, temporal pole (R) | 41 | 27 | -35 |
| Negative feedback, increasing with worse-than-expected, middle temporal gyrus (R) | 60 | -3 | -14 |
| Negative feedback, increasing with worse-than-expected, posterior temporal gyrus (R) | 65 | -54 | 8 |
| Negative feedback, increasing with worse-than-expected, amygdala (L) | -35 | 8 | -19 |
| central vmPFC | -2 | 40 | -4 |
| ventral vmPFC | -2 | 28 | -18 |
| anterior vmPFC | -4 | 58 | -8 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T; model-based parametric modulation) plus self-report questionnaires on substance use curiosity and exposure in an older subsample

**Population:** healthy children and early adolescents (community sample, 2nd-8th grade); substance use measures in an older subsample (7.4-14.6 years (mean 11.0 +/- 1.6); substance use subsample 10.9-14.6 years (mean 12.9 +/- 0.9))

**Sample size:** N = 261 recruited (7.4-14.6 years, mean 11.0 +/- 1.6; 54.7% female at birth; 2nd-8th grade; racially and socioeconomically diverse, southeastern US); 252 in learning-phase behavioral/model analyses (9 excluded for quality), 238 in fMRI analyses (14 more excluded for data loss or motion), 236 with usable test-phase data; substance use subsample n = 73 older participants (10.9-14.6 years, mean 12.9 +/- 0.9; 52.1% female), with n = 72 in fMRI-subsample correlations

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- our measures of household substance use cannot disentangle effects of social learning from inherited predispositions, nor can our measure of peer substance use fully distinguish effects of socialization from peer selection
- while our focus on prediction error-related activity in the striatum and anterior insula was theory-driven, activity in other brain regions likely interacts with these regions and contributes to reinforcement learning
- the social reinforcement delivered in the Finding Friendliness Task is not as quantifiable as monetary reinforcement, such ambiguity may better replicate how social feedback is processed in real-world environments
- the present task design cannot distinguish whether suboptimal responding during this phase reflects differences in learning, purposeful exploratory sampling, or choice stochasticity
- substance use data were available only for a smaller subset of the sample
- the distribution of ages represented in the sample was not sufficient for age-based comparisons
- this cross-sectional study design cannot establish causality

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: partly |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- learning_mode_description (MEDIUM: target content coded as the peer's dispositional friendliness following the authors' framing, although the Q value is formally an expected feedback outcome); all_models_tested n_params (MEDIUM: only the winning model's three parameters are explicit; other counts inferred from described structure); model_params beta mean (LOW: not reported anywhere); wc_rule3 (MEDIUM: simulations were run after fitting for validation, not before fitting); eligibility (MEDIUM: social agents are photographs with predetermined feedback, no live partner; kept eligible in line with other face-feedback social RL studies in the study space); coordinates_peak (HIGH for values, but Table S2 numbering gap suggests two clusters may be missing from the supplied supplement); effect_size (HIGH: many results are reported only as t/F statistics).

---

Study ID `8a156a2dace6d7716_s1` · [Open this study on the review website](../index.html#paper/flannery2026a)
