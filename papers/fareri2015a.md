# Fareri et al. (2015)

**Computational substrates of social value in interpersonal collaboration**

Fareri, D. S., Chang, L. J., & Delgado, M. R. (2015). Computational substrates of social value in interpersonal collaboration. *The Journal of Neuroscience, 35*(21), 8170-8180.

2015 · peer-reviewed journal · [DOI: 10.1523/JNEUROSCI.4775-14.2015](https://doi.org/10.1523/JNEUROSCI.4775-14.2015)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** With reciprocation rates held identical across a close friend, a stranger, and a computer, participants still invested more with the friend, and their choices were best explained by a model adding a partner-specific bonus on top of expected monetary return. Reward and medial prefrontal responses to reciprocation scaled with that bonus and with rated closeness, indicating that existing relationships enter the valuation of a cooperative outcome rather than only the interpretation of it.

**Research question (LLM generated):** Whether the value of a cooperative act depends on who the partner is, over and above the money it returns.

**Study focus (LLM generated):** Trust learning / collaboration learning -- how social value of reciprocation, modulated by relationship closeness, drives collaborative (trust) decisions over repeated interactions.

**Task description:** Participants played an iterated trust game with three partners (close friend, confederate stranger, computer) while undergoing fMRI. On each trial, participants chose to keep \$1 or invest (tripled to \$3 for partner), and the partner either reciprocated (even split) or defected; all partners reciprocated at a fixed 50% rate.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other's reciprocation/defection outcomes in trust game |
| Target (learns about) | Partner's social value for collaboration (trustworthiness modulated by relationship closeness) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β, θ (social value bonus) |
| θ, social parameter | theta |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (close friend [in-network], confederate [out-of-network], computer [nonsocial control])

**Agent constellation:** Dyadic-interactive (Iterated trust game in which the participant interacts with one partner at a time across trials (close friend, confederate, or computer, each played in separate blocks); partner reciprocation/defection outcomes are revealed each trial (though behaviorally scripted at a fixed 50% rate across all partners), constituting a two-party economic exchange with the partner also 'acting' each trial. The computer-partner condition serves as a nonsocial control within the same design.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Affective, moral and prosocial learning; Trust and trustworthiness; Reciprocity; Social affiliation and relational value

**Agent goal:**

- Prediction: Predicting the probability that a given partner will reciprocate an investment, updated trial by trial with a Rescorla-Wagner delta rule on share/keep feedback.
- Evaluation: Computing the expected value of investing as reciprocation probability times the monetary return plus a social value bonus scaled by the perceived trustworthiness/closeness of that specific partner.
- Action / policy: Selecting keep versus share on each trial via a softmax over the partner-specific expected value.

**Partner type:** mixed (A real same-sex close friend and a same-sex confederate presented as another participant (both actually preprogrammed to reciprocate on 50% of shared trials), plus an explicitly nonsocial computer partner.)

**Setting:** lab

**Stimuli:** Facial photographs of partners, monetary outcomes (\$0 / \$1.50)

**Keywords:** collaboration, medial prefrontal cortex, social network, social value, trust, ventral striatum

### Main results and effect sizes

- Main Results:
- Social value model fit participant behavior best (AIC = 77.73; pseudo-R^2 = 0.44) -- significantly better than expected value model (z = 4.46, p < 0.00001), expectation-learning model (z = 1.97, p < 0.05), and loss-gain RL model (z = 3.14, p < 0.002)
- Social reward bonus parameter varied by partner (F(2,50) = 12.90, p < 0.0001): in-network > out-of-network (t(25) = 4.84, p < 0.0001) and > computer (t(25) = 4.62, p < 0.001)
- Friend reciprocate > all other outcomes: bilateral ventral striatum (left: t = 6.03; right/caudate: t = 5.21) and mPFC BA9/10 (t = 5.74)
- Ventral striatal response to reciprocation predicted model-derived social value bonus (beta = 13.74, SE = 6.79, t = 2.02, p < 0.05)
- mPFC response to reciprocation predicted model-derived social value bonus (beta = 10.71, SE = 5.27, t = 2.03, p < 0.05)
- Social closeness predicted ventral striatal response to reciprocation (beta = 0.02, SE = 0.006, t = 3.39, p < 0.005) and mPFC response (beta = 0.03, SE = 0.007, t = 3.95, p < 0.0005)
- Prediction error correlated with left ventral striatum (x, y, z = -10, 1, -9; t = 5.35) and right caudate (x, y, z = 14, 16, 3; t = 6.04)
- Participants more likely to share with friend vs confederate (beta = 0.42, SE = 0.14, z = 2.90, p < 0.005) and vs computer (beta = 1.13, SE = 0.22, z = 5.24, p < 0.0001)

**Effect sizes:**

- Main Results:
- Social value model fit participant behavior best (AIC = 77.73; pseudo-R^2 = 0.44) -- significantly better than expected value model (z = 4.46, p < 0.00001), expectation-learning model (z = 1.97, p < 0.05), and loss-gain RL model (z = 3.14, p < 0.002)
- Social reward bonus parameter varied by partner (F(2,50) = 12.90, p < 0.0001): in-network > out-of-network (t(25) = 4.84, p < 0.0001) and > computer (t(25) = 4.62, p < 0.001)
- Friend reciprocate > all other outcomes: bilateral ventral striatum (left: t = 6.03; right/caudate: t = 5.21) and mPFC BA9/10 (t = 5.74)
- Ventral striatal response to reciprocation predicted model-derived social value bonus (beta = 13.74, SE = 6.79, t = 2.02, p < 0.05)
- mPFC response to reciprocation predicted model-derived social value bonus (beta = 10.71, SE = 5.27, t = 2.03, p < 0.05)
- Social closeness predicted ventral striatal response to reciprocation (beta = 0.02, SE = 0.006, t = 3.39, p < 0.005) and mPFC response (beta = 0.03, SE = 0.007, t = 3.95, p < 0.0005)
- Prediction error correlated with left ventral striatum (x, y, z = -10, 1, -9; t = 5.35) and right caudate (x, y, z = 14, 16, 3; t = 6.04)
- Participants more likely to share with friend vs confederate (beta = 0.42, SE = 0.14, z = 2.90, p < 0.005) and vs computer (beta = 1.13, SE = 0.22, z = 5.24, p < 0.0001)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (partner -- friend, confederate, or computer) [social] |
| Source content | outcome (reciprocation or defection) [social] |
| Target type | other (partner) [social] |
| Target content | state (social value / trustworthiness of collaboration with partner) [social] |

## Algorithmic level

**Winning model:** Social value model: EV_c(t) = P_c(t) * (1.5 + theta * T_c/max(T_c)); P_c updated via RW delta rule with learning rate alpha; softmax decision with inverse temperature beta. 3 free parameters: alpha (mean = 0.21, SE = 0.04), beta (mean = 0.59, SE = 0.08), theta [S] (mean = 2.64, SE = 0.29).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning with social value augmentation

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate): mean = 0.21 (SE = 0.04), bounded [0,1]
- beta (softmax inverse temperature): mean = 0.59 (SE = 0.08), bounded [0,1]
- theta [S] (social value bonus scaling): mean = 2.64 (SE = 0.29), bounded [0,5]

**Update rule (LLM generated):**

$$
P_c(t + 1) = P_c(t) + \alpha   (\gamma _c(t) - P_c(t))
$$

**Social term (LLM generated):**

$$
EV_c(t) = P_c(t)  (1.5 + \theta   (T_c / max(T_c)))
$$

**Social parameter(s):** theta [S] -- scales the social value bonus (normalized trustworthiness rating of partner) added to the financial outcome at reciprocation. Higher theta = greater social reward from reciprocation with a trusted partner.

**Social parameter, fitted value:** theta = 2.64 (SD = 0.29)

**Comparison metric:** AIC (Akaike Information Criterion). Compared using nonparametric Wilcoxon signed-rank tests due to deviations from normality. Also reported pseudo-R^2 and parameter recovery correlations.

**Fitting method:** Individual-level fit (MLE using fmincon with 100 random start locations per participant)

**Fitted data:** Choice behavior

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
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** Model-based fMRI (parametric regressors) + univariate GLM

Two GLMs were run: (1) a standard random-effects GLM with reciprocation/defection regressors per partner; (2) a model-based GLM with trial-by-trial prediction error and probability-of-sharing regressors from the social value model.

**Analysis type:** Whole-brain (cluster-corrected, p < 0.001 uncorrected height threshold, corrected to p < 0.05 whole-brain via Monte Carlo simulation, minimum 17 contiguous voxels / 459 mm^3)

**Contrasts:**

- Friend reciprocate > all other outcomes (VS bilateral, mPFC)
- Friend defect > all other outcomes (no reward regions significant)
- Parametric prediction error regressor (whole-brain)
- Brain-model relationship: extracted parameter estimates from VS and mPFC predicting model-derived theta

**Key regions:** VS, caudate, striatum, mPFC

**Regions, atlas parcels of the reported peaks (LLM generated):** striatum, dmPFC, TPJ, PCC/precuneus

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Fusiform gyrus (BA19) | 23 | -56 | -9 |
| Caudate nucleus (right VS) | 11 | 16 | 3 |
| Medial frontal gyrus (BA9/10, mPFC) | -1 | 55 | 15 |
| Ventral striatum | -19 | 7 | -6 |
| Postcentral gyrus (BA43) | 65 | -17 | 18 |
| Superior frontal gyrus (BA10) | 38 | 49 | 18 |
| Cuneus (BA18) | 5 | -92 | 9 |
| Precuneus (BA19) | 29 | -62 | 39 |
| Cuneus (BA18/17) | -4 | -86 | 12 |
| Caudate nucleus | 14 | 16 | 3 |
| Cingulate gyrus (BA31) | -1 | -35 | 30 |
| Ventral striatum | -10 | 1 | -9 |
| Middle occipital gyrus (BA37) | -46 | -68 | -6 |

## Study methodology, limitations and future directions

**Study design:** experiment (social network status of partner (close friend vs confederate vs computer), all reciprocating at fixed 50%)

**Field of study:** Neuroscience

**Method:** fMRI

**Population:** healthy adults (M=21.36)

**Sample size:** N = 26 (14 female; mean age = 21.36, SD = 3.67). Originally 29 pairs; 3 excluded (excessive head motion, sleeping, missing condition).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported.

**Role of modeling:** mediator / correlate (The model-derived social value bonus (theta) was higher for the close friend than the confederate or computer and correlated with ventral striatum/mPFC outcome activity, explaining greater collaboration with friends despite equal reinforcement.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Cannot completely rule out that participants selectively discounted negative outcomes from friends rather than receiving enhanced social value
- "Although we cannot completely rule out this possibility, we believe that our results speak more to the assignment of added social value to reciprocation from a close friend"
- Cannot fully disentangle contributions of concerns for efficiency, other-regarding preferences, and social value of relationship
- "future studies may aim to disentangle contributions of concerns for efficiency, other-regarding preferences, and the social value of a relationship as motivation for collaborative decisions

**Future directions (from the paper):**

- Future studies may aim to disentangle contributions of concerns for efficiency, other-regarding preferences, and the social value of a relationship as motivation for collaborative decisions.
- To date, however, only a handful of investigations have used this technique in the social domain, an exciting direction for social neuroscience that allows us to test mechanistic hypotheses regarding social behavior.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | shared |

## Fields flagged low or medium confidence

- Coordinates: HIGH confidence but note they are in Talairach space, not MNI
- Model comparison (social value vs. partner reciprocation value): MEDIUM -- the two models did not significantly differ (p = 0.26), yet social value is declared winning model based on parsimony and theoretical preference
- WC Rule 8 (validate winning model): MEDIUM -- simulations shown but not a formal posterior predictive check

## Task figure

![Task figure](../task_figures/a713034c4a22ef323.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a713034c4a22ef323_s1` · [Open this study on the review website](../index.html#paper/fareri2015a)
