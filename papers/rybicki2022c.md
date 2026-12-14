# Rybicki (2022), Study 2 of 2

**The influence of genetic variation in monoamine transporters on social and individual learning. In**

Rybicki, A. J. (2022). The influence of genetic variation in monoamine transporters on social and individual learning. In *Domain-general versus domain-specific learning mechanisms: Neurochemical mechanisms and relevance to autism* (Chapter 4) [Doctoral thesis, University of Birmingham].

2022 · thesis

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Studies in this paper: [Study 1](rybicki2022b.md) · Study 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Clinical or lesion, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether social and individual learning share common dopaminergic and serotonergic mechanisms, specifically whether genetic variation in dopamine- (DAT, COMT) and serotonin-related (SERT) polymorphisms has different effects on social versus individual learning.

**Study focus (LLM generated):** Neurochemical (genetic) mechanisms of social vs. individual learning; whether dopamine- and serotonin-related genetic polymorphisms (DAT, COMT, SERT) differentially affect social versus individual learning.

**Task description:** Participants completed an online probabilistic social learning task choosing between blue and green shapes for points, with an orange frame indicating the social advice (most popular prior participants' choice); probabilities for both reward and social advice accuracy varied across stable and volatile phases.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self (own reward outcomes); group (social advice from previous participants) |
| Target (learns about) | World (reward contingencies of blue/green shapes); group (reliability of social advice) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_individual_volatile, α_individual_stable, α_social_volatile, α_social_stable, β, ζ |
| θ, social parameter | alpha_social_volatile |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (group of 4 previous participants, simulated)

**Agent constellation:** Group

**Topic (LLM generated):** Advice, instruction and communicated information; Learning strategies, modalities and selection; Uncertainty and change; Social cue integration; Source credibility and expertise; Individual versus social learning trade-off; Uncertainty and change

**Agent goal:**

- Prediction: Predicting on each trial whether blue or green will be rewarded, from own reward history (alpha_individual) and from the group's recommendation (alpha_social), under stable and volatile contingencies.
- Evaluation: Evaluating how much weight to give the social frame relative to own reward history when choosing (the decision-rule parameter zeta), and tracking the current accuracy of the group's advice.

**Partner type:** artificial (The orange frame was described as the modal choice of four previous participants, but the social information followed a predetermined probabilistic schedule with stable and volatile phases (Fig. 4.1A); no real prior participants' choices were used.)

**Setting:** online

**Stimuli:** Abstract shapes (blue/green), orange frame (social cue), blue/green feedback indicator, reward progress bar

### Main results and effect sizes

- Significant main effect of information type on alpha: alpha_individual > alpha_social (F(1,567) = 256.521, eta_p^2 = 0.311, BF_incl > 100)
- SERT: significant volatility x SERT interaction on alpha (F(2,567) = 4.535, eta_p^2 = 0.016); S/L carriers showed lower alpha in volatile vs. stable phases
- SERT: main effect on zeta (F(2,567) = 6.326, eta_p^2 = 0.022, BF_incl = 7.681); s-allele carriers showed higher social weighting
- SERT: NO genotype x information type interaction (F(2,567) = 1.019, eta_p^2 = 0.004, BF_excl = 18.891)
- DAT: significant genotype x information interaction (F(2,567) = 3.571, eta_p^2 = 0.012, BF_incl = 2.686); 9/9 carriers showed larger difference between alpha_individual and alpha_social
- DAT: NO genotype x information x volatility interaction (BF_excl = 16.950)
- COMT: no main or interaction effects
- S/L SERT carriers showed highest accuracy (mean = 0.626) vs. S/S (0.613; d not reported) -- difference significant
- Higher alpha in stable vs. volatile phases overall (d = 0.086)

**Effect sizes:**

- eta_p^2 = 0.311 (information type main effect); eta_p^2 = 0.016 (SERT x volatility); eta_p^2 = 0.022 (SERT on zeta); eta_p^2 = 0.012 (DAT x information); d = 0.086 (stable vs. volatile alpha)

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (reward feedback -- blue/green indicator) [non-social] |
| Target type | world [non-social] |
| Target content | state (reward probability associated with blue/green shapes) [non-social] |

## Algorithmic level

**Winning model:** RW (4 alpha: alpha_individual_volatile, alpha_individual_stable, alpha_social_volatile, alpha_social_stable; 1 beta; 1 zeta)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_individual_volatile: learning rate for individual info in volatile phases
- alpha_individual_stable: learning rate for individual info in stable phases
- alpha_social_volatile [S]: learning rate for social info in volatile phases
- alpha_social_stable [S]: learning rate for social info in stable phases
- beta: inverse decision temperature
- zeta [S]: weighting of social relative to individual information  Mean fitted alpha values (untransformed, overall): alpha_stable = 0.231 (SE 0.005), alpha_volatile = 0.221 (SE 0.005); alpha_individual ~0.520 (sqrt-transformed SE 0.008), alpha_social ~0.361 (sqrt-transformed SE 0.008)  Optimal alpha values: alpha_optimal_individual_stable = 0.16, alpha_optimal_individual_volatile = 0.21, alpha_optimal_social_stable = 0.17, alpha_optimal_social_volatile = 0.19

**Update rule (LLM generated):**

```text
V_{(i+1)} = V_i + α(r_i − V_i) (Appendix 2.3.1 'Perceptual model', p. 19 of the appendices; Chapter 4 Methods 4.2.5 refers to Appendix 3.2 which reuses this model), estimated simultaneously for individual and social information with four α: α_individual_stable, α_individual_volatile, α_social_stable, α_social_volatile
```

**Social term (LLM generated):**

$$
vB_{(i+1)} = \zeta (V_{socialadviceweighted}(i+1)) + (1 - \zeta )(V_{individual}(i+1))
$$

**Social parameter(s):** zeta [S] -- weighting of social relative to individual information; s-allele SERT carriers showed significantly higher zeta (more social weighting). alpha_social [S] -- social learning rates.

**Social parameter, fitted value:** alpha_social_volatile = 0.231 (SD = SE=0.005)

### Model comparison

- Same 8-model set as Chapter 3 (see above). Model 4 selected based on AIC BMS (exceedance probability = 1
- posterior model probability = 1).

**Comparison metric:** AIC (random-effects Bayesian model selection) and LME (free energy)

**Fitting method:** individual-level-fit (MAP estimation, TAPAS toolbox)

**Fitted data:** choice behavior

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** genetics / online / behavioral

**Population:** clinical (18–80)

**Sample size:** N = 570 (after exclusions from N = 803 initial, then N = 693 with common genotypes); aged 18-80, mean 27.50 (SD 9.1); 56.1% female. DAT groups: 9/9 n=32, 9/10 n=208, 10/10 n=330. SERT groups: s/s n=185, s/l n=262, l/l n=123.

**Publication type:** thesis

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Social/individual nature confounded with primary/secondary status
- DAT 9/9 group small and may skew results
- directional effects of DAT polymorphisms on DAT expression difficult to interpret
- SERT polymorphism accounts for only ~25-30% of changes in 5-HT reuptake
- genetic variation approach less precise than pharmacological manipulation
- online data collection.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

---

Study ID `aa28098964fa29f4a_s2` · [Open this study on the review website](../index.html#paper/rybicki2022c)
