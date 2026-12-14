# Kleberg et al. (2023)

**Social feedback enhances learning in Williams syndrome**

Lundin Kleberg, J., Willfors, C., Björlin Avdic, H., Riby, D., Galazka, M. A., Guath, M., Nordgren, A., & Strannegård, C. (2023). Social feedback enhances learning in Williams syndrome. *Scientific Reports*, *13*, 164. https://doi.org/10.1038/s41598-022-26055-8

2023 · peer-reviewed journal · [DOI: 10.1038/s41598-022-26055-8](https://doi.org/10.1038/s41598-022-26055-8)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Social feedback improved accuracy and consistency only in Williams syndrome, where it shifted the balance of weighting toward reward and away from loss, while typically developing participants and those with other intellectual disability learned the same regardless of feedback type. The motivational value of a social signal is therefore not uniform and can be selectively amplified in a condition characterized by strong social approach.

**Research question (LLM generated):** Whether feedback in the form of a smiling face supports probabilistic reward learning better than equivalent nonsocial feedback, and whether this depends on the population.

**Study focus (LLM generated):** Probabilistic reward learning with social vs non-social reward stimuli (smiling-face animation vs gold coins) in Williams syndrome, other intellectual disability, and TD controls

**Task description:** Participants completed two rounds (social, non-social feedback; counterbalanced) of a 75-trial probabilistic reward learning task in which they chose between two stimuli with reward probabilities of 2/3 and 1/3. Correct choices were followed by either an animated smiling face (social condition) or animated gold coins (non-social condition), while incorrect choices always produced an animated "X" with "you lost!" text.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; social feedback (animated smiling face) or non-social feedback (animated gold coins) for correct choices; loss feedback (animated X) for incorrect choices. |
| Target (learns about) | World; which of two stimuli has higher reward probability (stimulus-reward contingencies). |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, β, d |
| θ, social parameter | d |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), no interactive partner. Three groups: Williams syndrome (n=25), intellectual disability of other etiology (n=24), typically developing controls (n=56).

**Agent constellation:** Individual (The 'social' condition uses an animated smiling face as a feedback stimulus rather than a live social partner or target; no other agent is present or responds to the participant during the task.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Social affiliation and relational value; Motivation and social value orientation [medium confidence]

**Agent goal:**

- Evaluation: Learning which of two balloon stimuli has the higher reward probability (2/3 vs 1/3), with fitted reward and punishment weights indexing how gains and losses are valued.
- Action / policy: Choosing between the two balloon stimuli on each of 75 trials per round, with choice consistency (inverse temperature) as a fitted parameter.

**Partner type:** none (No social counterpart at all: the 'social' reward was a pre-recorded animated smiling female face from the Amsterdam Dynamic Facial Expression Set, not an interacting or evaluating agent.)

**Setting:** online

**Stimuli:** Abstract stimuli (colored balloons), animated smiling face (social feedback from ADFES), animated gold coins (non-social feedback), animated X (loss feedback).

### Main results and effect sizes

- Main Results:
- Social feedback increased correct choices in WS (p.correct social > non-social; d = 0.58, p = 0.024)
- Social feedback increased choice consistency in WS (p.consistent social > non-social; d = 0.55, p = 0.003)
- No significant effects of social feedback condition in TD or ID groups on choice behavior
- WS group showed lower loss/reward weight (d parameter) in social vs non-social condition (d = -0.44, p = 0.027), indicating shift toward reward sensitivity
- Group x condition interaction on d parameter (chi-squared = 10.85, p = 0.004, f-squared = 0.031)
- Group x condition interaction on p.correct (chi-squared = 10.18, p = 0.006, f-squared = 0.03)
- Group x condition interaction on p.consistent (chi-squared = 21.97, p < 0.001, f-squared = 0.03)
- Strong negative correlation between p.correct and d in social condition in WS (rs = -0.88, p < 0.001)
- Learning rate higher in WS and ID than TD (alpha: group effect chi-squared = 20.71, p < 0.001, f-squared = 0.13)
- Loss/reward weight higher in WS and ID than TD (d: group effect chi-squared = 23.62, p < 0.001, f-squared = 0.16)

**Effect sizes:**

- Main Results:
- Social feedback increased correct choices in WS (p.correct social > non-social; d = 0.58, p = 0.024)
- Social feedback increased choice consistency in WS (p.consistent social > non-social; d = 0.55, p = 0.003)
- No significant effects of social feedback condition in TD or ID groups on choice behavior
- WS group showed lower loss/reward weight (d parameter) in social vs non-social condition (d = -0.44, p = 0.027), indicating shift toward reward sensitivity
- Group x condition interaction on d parameter (chi-squared = 10.85, p = 0.004, f-squared = 0.031)
- Group x condition interaction on p.correct (chi-squared = 10.18, p = 0.006, f-squared = 0.03)
- Group x condition interaction on p.consistent (chi-squared = 21.97, p < 0.001, f-squared = 0.03)
- Strong negative correlation between p.correct and d in social condition in WS (rs = -0.88, p < 0.001)
- Learning rate higher in WS and ID than TD (alpha: group effect chi-squared = 20.71, p < 0.001, f-squared = 0.13)
- Loss/reward weight higher in WS and ID than TD (d: group effect chi-squared = 23.62, p < 0.001, f-squared = 0.16)

### Source and target

| Role | Coded value |
|---|---|
| Source type | world (task feedback) [social in social condition; non-social in non-social condition] |
| Source content | outcome (win/loss feedback) [non-social] |
| Target type | world (stimulus-reward associations) [non-social] |
| Target content | stimulus (which of two stimuli has higher reward probability) [non-social] |

## Algorithmic level

**Winning model:** Fictitious update RL + reward/punishment sensitivity (Model 5: alpha, beta, d); V(c)_{t+1} = V(c)_t + alpha(r_t - V(c)_t); V(nc)_{t+1} = V(nc)_t + alpha(1 - r_t - V(nc)_t); r = 1-d (win), r = -d (loss); softmax with beta.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha (learning rate, range 0-1): degree of value updating after each outcome. Mean fitted values: WS social = 0.69 (SD=0.31), WS non-social = 0.79 (SD=0.19); ID social = 0.69 (SD=0.30), ID non-social = 0.71 (SD=0.23); TD social = 0.52 (SD=0.33), TD non-social = 0.46 (SD=0.32).
- beta (exploitation/exploration balance, range 0 to infinity): determines choice determinism via softmax. Mean fitted values: WS social = 2.88 (SD=1.20), WS non-social = 2.76 (SD=0.88); ID social = 2.44 (SD=1.27), ID non-social = 2.03 (SD=1.23); TD social = 2.26 (SD=1.07), TD non-social = 2.50 (SD=1.15).
- d (loss/reward weight, range 0-1) [S]: relative subjective value of losses vs rewards. d > 0.5 = higher weight to losses; d < 0.5 = higher weight to rewards. Mean fitted values: WS social = 0.69 (SD=0.28), WS non-social = 0.80 (SD=0.23); ID social = 0.63 (SD=0.33), ID non-social = 0.67 (SD=0.26); TD social = 0.48 (SD=0.28), TD non-social = 0.41 (SD=0.25).

**Update rule (LLM generated):**

$$
V(c)_{t+1} = V(c)_t + \alpha (r_t - V(c)_t); V(nc)_{t+1} = V(nc)_t + \alpha (1 - r_t - V(c)_t); r = 1 - d if win
$$

**Social parameter(s):** d (loss/reward weight) [S] -- the relative subjective value of losses versus rewards. Social feedback specifically reduced d in the WS group (shifting balance toward reward sensitivity), mediating the beneficial effect of social feedback on learning performance.

**Social parameter, fitted value:** d = 0.69 (SD = 0.28, range 0–1)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Model 1: Basic RL | Rescorla-Wagner | 2 | AIC (Akaike weights) |
| Model 2: Separate learning rates RL | Rescorla-Wagner | 3 | AIC (Akaike weights) |
| Model 3: RL + reward/punishment sensitivity | Rescorla-Wagner | 3 | AIC (Akaike weights) |
| Model 4: Fictitious update RL | Rescorla-Wagner (fictitious update) | 2 | AIC (Akaike weights) |
| Model 5: Fictitious update RL + reward/punishment sensitivity (WINNING) | Rescorla-Wagner (fictitious update) | 3 | AIC (Akaike weights) |
| Model 6: Choice Kernel | Choice kernel | 2 | AIC (Akaike weights) |
| Model 7: Alternating choices | Non-learning (deterministic alternation) | 0 | AIC (Akaike weights) |
| Model 8: Random responding | Non-learning (random) | 0 | AIC (Akaike weights) |

**Comparison metric:** AIC (Akaike Information Criterion), transformed to Akaike weights.

**Fitting method:** individual-level-fit (maximum likelihood estimation with empirical Gaussian priors from stage 1; repeated 50 times with random starting points to avoid local minima)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** mixed (social vs non-social feedback (within-subject condition) crossed with clinical group (Williams syndrome vs intellectual disability vs typically developing controls))

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral / online (majority online via Pavlovia; 12 participants in-lab)

**Population:** mixed (7–51)

**Sample size:** N = 105 total (WS: n=25, ages 7-51, M=24.12, SD=12.26; ID: n=24, ages 6-51, M=19.72, SD=12.51; TD: n=56, ages 6-50, M=27.82, SD=15.88). WS IQ M=56.88 (SD=10.54). TD estimated IQ M=102.5 (SD=10.49). Some participants excluded from individual conditions due to data rejection criteria.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (A group x condition interaction on d showed that in the WS group social (vs non-social) feedback lowered the loss/reward weight (more reward-weighting), and lower d in the social condition correlated strongly with better performance (rs=-0.88), so the d parameter mediated the social-feedback learning benefit specific to WS; alpha and d were also higher in WS/ID than TD across conditions.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Sample size in the WS and ID groups was small
- study data were largely collected online with lack of exact control over settings
- small sample size in the ID group did not allow formal statistical comparisons between included conditions (22q11 deletion syndrome, Fragile X, Coffin-Siris, Sotos syndrome).

**Future directions (from the paper):**

- An interesting question for future longitudinal studies is whether this bias to learn primarily from negative outcomes in WS is relatively independent of experience or emerges through interaction with the environment.
- Since mental state attribution is challenging for many individuals with WS, an interesting area for future studies is whether facilitating effects of social feedback would extend to tasks framed as learning others' preferences or mental states.
- An interesting question for future studies is how social and non-social feedback for losses would affect reinforcement learning in WS.
- Sample size in the WS and ID groups was small, and the small sample size in the ID group did not allow formal statistical comparisons between the included genetic conditions.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- learning_mode: MEDIUM -- the "social" element is feedback modality (smiling face), not a social source per se. The source is arguably the task/world delivering feedback in social vs. non-social form. Categorized source type as conditional on condition.
- social_param: MEDIUM -- d is not inherently a social parameter; it is a general loss/reward weight parameter that was differentially affected by social feedback in the WS group only.
- model_family: HIGH -- clearly a Rescorla-Wagner delta-rule model with fictitious updating.
- All choice behavior and model parameter values: HIGH -- directly reported in tables.

---

Study ID `a058c75e2ab740b1d_s1` · [Open this study on the review website](../index.html#paper/lundinkleberg2023a)
