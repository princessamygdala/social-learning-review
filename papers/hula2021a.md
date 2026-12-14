# Hula et al. (2021)

**Multi-round trust game quantifies inter-individual differences in social exchange from adolescence to adulthood**

Hula, A., Moutoussis, M., Will, G.-J., Kokorikou, D., Reiter, A. M., Ziegler, G., NSPN Consortium, Bullmore, E., Jones, P. B., Goodyer, I., Fonagy, P., Montague, P. R., & Dolan, R. J. (2021). Multi-round trust game quantifies inter-individual differences in social exchange from adolescence to adulthood. *Computational Psychiatry*, *5*(1), 102–118. https://doi.org/10.5334/cpsy.65

2021 · peer-reviewed journal · [DOI: 10.5334/cpsy.65](https://doi.org/10.5334/cpsy.65)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), behavioral, Healthy adults, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Almost all of the demographic structure in how much people entrusted to a partner ran through risk aversion, which fell with age and with intelligence, while depth of theory of mind and planning horizon showed no demographic patterning. Demographic differences in trust behavior may reflect general attitudes toward uncertainty rather than differences in social reasoning.

**Research question (LLM generated):** Which computational traits underlying behavior in a repeated trust game vary with age, sex, intelligence and socioeconomic background.

**Study focus (LLM generated):** Trust learning; developmental and individual differences (age, sex, IQ, socio-economic status) in risk aversion and inequality aversion during a multi-round investor-trustee game, modeled with an I-POMDP that also estimates theory-of-mind depth, planning and irritability (no demographic effects on these)

**Task description:** Participants played the role of investor in a 10-round multi-round trust game with an anonymous partner (actually a computer algorithm emulating healthy adult trustees). Each round, the investor received 20 monetary units, chose how much to invest (investment tripled by experimenter), and the trustee decided how much to return.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (anonymous trustee partner); trustee's repayment actions across rounds |
| Target (learns about) | Other (anonymous trustee partner); partner's inequality aversion and irritability traits |
| f, model | Bayesian inverse planning or inverse RL |
| θ, parameters | α (inequality aversion), ω (risk aversion), k (ToM level), P (planning horizon), ζ (irritability), q(ζ) (irritation awareness), β (inverse temperature); all on discrete grids |
| θ, social parameter | α |
| Y, fit to | choice behavior (investment amounts across 10 rounds) |

## Computational level

**Players:** Single agent (participant as investor), dyadic (anonymous trustee partner; computer algorithm)

**Agent constellation:** Dyadic-interactive (10-round multi-round trust game: investor and trustee both act each round (investor invests, trustee returns a portion), with each round's outcome informing the next — a genuine live back-and-forth exchange, even though the trustee is in fact a computer algorithm emulating trustee behavior.)

**Topic (LLM generated):** Mentalizing and social inference; Social exchange; Trust and trustworthiness; Reciprocity; Fairness and inequity; Strategic and recursive reasoning

**Agent goal:**

- Prediction: Predicting how much of a tripled investment the trustee will return in the coming round.
- Inference: Inferring the trustee's latent characteristics (their inequality aversion/guilt and their propensity to rupture cooperation) from the sequence of repayments, under partial observability.
- Evaluation: Valuing each candidate investment by trading off retained (risk-free) money against returned money, weighted by socio-economic exchange risk aversion and by a guilt term over advantageous inequality.
- Action / policy: Choosing how many of the 20 play-coins to transfer to the trustee in each of the ten rounds.
- Simulation / planning: Planning over the remaining rounds of the ten-round exchange (planning horizon parameter P) while recursively modeling the trustee's model of the investor (theory-of-mind level k).

**Partner type:** artificial (Participants were told their partner was an anonymous peer from the same study at another site; the trustee was in fact a computer algorithm matching the situation to a database of recorded healthy adult trustee interactions. Participants were debriefed at the end.)

**Setting:** lab

**Stimuli:** Monetary units (play-coins), numerical investment/return decisions, binary feedback on trustee repayment

**Keywords:** Development, Trust, I-POMDP, Gender Difference, IQ Effects, Model Based, Age, Adolescent, Risk Aversion, Socio-Economic Status

### Main results and effect sizes

- Main Results:
- Model parameters explained 69% of variance in total investment (adjusted R² = 0.69)
- Risk aversion alone explained 49% of investment variance (adjusted R² = 0.49)
- Significant negative effect of age on risk aversion (b = −0.3, p < 10⁻⁵)
- Significant negative effect of IQ on risk aversion (b = −0.43, p < 10⁻¹⁰)
- Significant effect of sex on risk aversion (b = 0.82, p < 10⁻¹⁰; females more risk averse)
- Sex difference in total earnings (d = 0.44; males earned more)
- Significant effect of SES on risk aversion (b = 0.19, p = 0.04; higher deprivation = more risk averse)
- Significant quadratic SES effect on risk aversion (b = −0.12, p = 0.01)
- Significant effect of sex on inequality aversion (b = 0.47, p = 0.001; females more inequality averse)
- Marginally significant effect of age on inequality aversion (b = 0.14, p = 0.06)
- Significant effect of IQ on inverse temperature (b = 0.024, p = 0.03)

**Effect sizes:**

- R² = 0.69 (full model on investment); R² = 0.49 (risk aversion alone); d = 0.44 (sex difference in earnings); see regression coefficients above

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (anonymous trustee partner) [social] |
| Source content | action/policy (trustee's repayment decisions) [social] |
| Target type | other (anonymous trustee partner) [social] |
| Target content | state (mental state; inequality aversion, irritability traits) [social] |

## Algorithmic level

**Winning model:** I-POMDP (7 params: α inequality aversion, ω risk aversion, k ToM level, P planning horizon, ζ irritability, q(ζ) irritation awareness, β inverse temperature)

**Family:** Bayesian inverse planning or inverse RL

**Family, as the paper names it (from the paper):** POMDP

**Class:** Multi-agent belief updating / interactive planning under partial observability

**MB / MF / Bayesian:** MB

**Learning algorithm class (LLM generated):** model-based RL

**Parameters** ([S] marks a social parameter):

- α (inequality aversion/guilt) [S]: sensitivity to unfair outcomes against the other player; values {0, 0.4, 1}; inferred interactively during task
- ω (risk aversion): multiplier for value of money kept over money returned by partner; values {0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6, 1.8}
- k (ToM level) [S]: number of recursive mentalizing steps about the other player; values {0, 1, 2, 3, 4}
- P (planning horizon): number of steps planned ahead; values {1, 2, 3, 4}
- ζ (irritability) [S]: shift toward punishment behavior when partner actions fall below expectations; values {0, 0.25, 0.5, 0.75, 1}; inferred interactively during task
- q(ζ) (irritation awareness) [S]: awareness of partner irritability; values {0, 1, 2, 3, 4}
- β (inverse temperature): choice stochasticity; values {1/4, 1/3, 1/2, 1}  Mean fitted values not reported in the paper (only distributions shown in figures).

**Social term (LLM generated):**

$$
u_I = \chi _I - \alpha _I\cdot max(\chi _I - \chi _T, 0)
$$

**Social parameter(s):** - α (inequality aversion/guilt): sensitivity to inequitable outcomes between self and partner - k (ToM level): recursive mentalizing depth about partner's beliefs - ζ (irritability): propensity for punishment behavior following unsatisfactory partner actions - q(ζ) (irritation awareness): prior belief about partner's irritability

**Social parameter, fitted value:** α

### Model comparison

- [{"name": "I-POMDP (full 7-parameter model)", "family": "I-POMDP", "n_params": 7, "metric": "NLL + AIC stepwise selection for regression models"}]
- Note: Only one computational model of behavior was tested (the I-POMDP). Multiple regression models were compared for demographic predictors using AIC stepwise selection, but these are statistical models, not competing computational models of the task.

**Comparison metric:** Maximum likelihood estimation (exhaustive grid search over discrete parameter space); NLL = 8.13 average per subject. AIC used for stepwise regression model selection on demographic predictors.

**Fitting method:** individual-level-fit (exhaustive search over all parameter combinations per subject, selecting parameter vector with lowest NLL)

**Fitted data:** choice behavior (investment amounts across 10 rounds)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A (behavioral study only)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychiatry / Computational psychiatry

**Method:** behavioral

**Population:** healthy adults (14–25)

**Sample size:** N = 784 (403 female, 381 male); age range 14–25, mean age 19.05, SD = 2.96; from NSPN cohort (London and Cambridge)

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Cross-sectional study: I-POMDP model parameters were regressed on demographic subject variables; risk aversion decreased with age and IQ and was higher in females and lower-SES participants, and inequality aversion was higher in females.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Overall, the reliability, predictive and construct validity of MRT tasks remain to be better established"
- "the model parameters needed to be discrete because of computational limitations"
- "parameter recoverability is always subject to limitations, in particular in a task where partner actions strongly influence the dynamics of the interaction"
- "only 1 dyad is available per subject"
- "The cross-sectional nature of the present sample limited us to statements about population distributions rather than within-subject, developmental effects"
- "the validity of 'risk aversion' in socio-economic exchanges needs to be characterised both in terms of test-retest but also construct validity

**Future directions (from the paper):**

- Changes in task design that may address some of these issues in the future include providing trustees with a base income as well, ensuring that the trustee can always act non-trivially or obtaining multiple games per subject.
- The validity of 'risk aversion' in socio-economic exchanges needs to be characterized both in terms of test-retest but also construct validity, including its relation to other measures of risk preference.
- The cross-sectional nature of the present sample limited us to statements about population distributions rather than within-subject, developmental effects.
- Studies that focus specifically on sex or gender and socio-economic status may be necessary to further investigate the mechanisms through which they shape decision making and risk aversion.
- Changes in trust behavior have been related to neural results on cortical thickness, which can provide a venue for further research using structural MRI and resting state data in combination with multi round trust game data.
- The relation between risk aversion in the trust game and depressive symptoms warrants further investigation.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | structural; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `all_models_tested`: MEDIUM — only one computational model described; multiple regression models were used for demographic analysis but these are statistical not computational models of the task
- `model_params` (mean fitted values): LOW — distribution figures shown but no mean fitted values reported in text
- `wc_guidelines` rule 5 (parameter recovery): MEDIUM — recovery shown only for risk aversion, not other parameters; scored as Partial
- `wc_guidelines` rule 8 (model validation): MEDIUM — variance explained reported but no formal posterior predictive check; scored as Partial

## Task figure

![Task figure](../task_figures/a0b98d98d2ba787b1.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a0b98d98d2ba787b1_s1` · [Open this study on the review website](../index.html#paper/hula2021a)
