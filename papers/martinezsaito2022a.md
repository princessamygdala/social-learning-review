# Martinez-Saito et al. (2022)

**Mine or ours? Neural basis of the exploitation of common-pool resources**

Martinez-Saito, M., Andraszewicz, S., Klucharev, V., & Rieskamp, J. (2022). Mine or ours? Neural basis of the exploitation of common-pool resources. Social Cognitive and Affective Neuroscience, 17(9), 837-849. https://doi.org/10.1093/scan/nsac008

2022 · peer-reviewed journal · [DOI: 10.1093/scan/nsac008](https://doi.org/10.1093/scan/nsac008)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Why do people over-exploit unregulated common (shared) resources but preserve similar private resources, and whether social comparison with co-harvesters modulates ventral striatal value/learning signals that facilitate overharvesting.

**Study focus (LLM generated):** Learning and value updating in a common-pool resource (CPR) social dilemma: how social comparison with competing co-harvesters modulates reward prediction errors and drives overexploitation of a shared resource, relative to a structurally identical private (nonsocial) resource.

**Task description:** Participants repeatedly chose one of three net sizes (1, 2 or 3 fish) to harvest from a lake whose remaining stock was multiplied by 1.5 each trial and whose session ended immediately if the stock was exhausted, earning 0.25 Swiss Francs per fish over 16 sessions of up to 8 trials. In the social condition two anonymous co-fishers (pre-recorded choices of two deliberately selected highly competitive pilot participants) also harvested from the same lake, whereas in the between-subjects nonsocial condition the numerically identical stock reductions were framed as fish migrating to two neighboring private lakes.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Own monetary payoff jointly with the two other players' catches/payoffs (social comparison); in the nonsocial condition, own payoff jointly with the amount of fish lost to migration |
| Target (learns about) | Expected value of one's own harvesting actions (the three net sizes) from a depleting shared or private resource |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (inverse temperature), theta_s (social comparison weight) |
| Y, fit to | choice behavior (trial-by-trial net-size choices); the fitted models were then used to generate latent variables (sRPE, nRPE, social comparison and sustainability components) that entered the fMRI GLM as parametric regressors |

## Computational level

**Players:** Single agent (participant) embedded in a 3-player group in the social condition (2 anonymous pre-recorded co-players, non-contingent); single agent alone against nature in the nonsocial condition (fish migration). Between-subjects assignment; no communication, no institutional rule-setting, full anonymity.

**Agent constellation:** Group

**Topic (LLM generated):** Social exchange; Collective foraging and resource sharing; Reciprocity; Fairness and inequity

**Agent goal:**

- Prediction: Predicting the reward value of each of the three net sizes (1, 2 or 3 fish) from a depleting resource, with Q-values updated by a prediction error that in the social condition combines own payoff with the social comparison against the two others' average catch.
- Evaluation: Evaluating outcomes relative to others (own payoff minus others' average payoff, weighted by θs) in the social condition, and relative to a sustainable catch level (sustainability component weighted by θn) in the private condition.
- Action / policy: Selecting on each trial which net size (1, 2 or 3 fish) to harvest, trading immediate catch against depletion of the stock that ends the session, via a softmax over learned values.

**Partner type:** human (The two co-fishers in the social condition were pre-recorded choice sequences of real participants from a pilot behavioral study (surrogates), replayed non-contingently; participants were told they were interacting with real partners who would be paid according to the scanned choices, and debriefing indicated they believed this. The nonsocial condition had no social counterpart (fish 'migration').)

**Setting:** lab

**Stimuli:** Three fishing-net size options (1, 2 or 3 fish), on-screen counts of remaining fish stock, trial feedback screens showing own catch and then either the two other players' catches (social) or the number of migrated fish (nonsocial), and monetary payoffs (0.25 CHF per fish).

### Main results and effect sizes

- Participants depleted the shared resource faster in the social than the nonsocial condition: 6.28 (s.d. = 0.52) vs 6.93 (s.d. = 1.06) trials per session (t(48) = 2.703; no standardized effect size reported)
- Different harvesting styles across conditions: Net Size x Condition interaction F(2.45) = 15.41; the smallest net was used more often in the nonsocial condition and the largest net more often in the social condition
- After others overexploited (6 fish taken), participants overharvested on the next trial, whereas an identical 6-fish loss framed as migration triggered a trend toward preservation: Resource Reduction x Condition interaction F(2.45) = 9.67
- Individual social comparison weight theta_s correlated with the relative increase in harvesting after resource depletion by others (r = 0.49, n = 24)
- Model comparison: the social learning model won in the social condition (aggregate BIC 4895.0 vs RW 4957.0, nonsocial 5104.2, FS 5114.7, null 5412.5; exceedance probability 0.4952; McFadden pseudo-R-squared 0.1681), whereas in the nonsocial condition the sustainable nonsocial model (BIC 6208.1, exceedance probability 0.3170) was essentially tied with plain Rescorla-Wagner (BIC 6208.9, exceedance probability 0.3040)
- Model Type x Condition interaction on BIC confirmed model-condition congruence: F(4192) = 5.86 in the LME-based ANOVA and F(1,48) = 8.98 in a mixed ANOVA
- Sharp resource depletion (6 fish removed) produced ventral striatum deactivation relative to moderate depletion (2-4 fish) in both conditions: main effect of CPR decrease F(1,86) = 10.06; main effect of Condition (smaller ventral striatal activation in the social condition) F(1,86) = 5.62; the Condition x CPR decrease interaction was not supported (F(1,86) = 2.44)
- Ventral striatum activity was parametrically and negatively related to CPR depletion (positively related to remaining stock), with the sign of the relation to preservation behavior reversed between social and private resources
- Social RPE modulated ventral striatum activity in the social group (t(21) = 2.19) with no evidence in the nonsocial group (t(23) = 1.52); nonsocial RPE modulated ventral striatum in the nonsocial group at t = 2.04 (P = .053); the group dissociation was t = 2.79 for nRPE and t = 1.97 (P = .062) for sRPE
- No evidence that either RPE modulated vmPFC activity (social t = 1.32; nonsocial t = 1.06 for sRPE; t = 1.58 and t = 1.80 for nRPE)
- A hybrid model weighting sRPE and nRPE recovered condition-sensitive weights (xi = 0.26 +/- .07 social vs xi = 0.61 +/- .06 nonsocial, s.e.m.)
- Supplementary PPI analysis (Figure S4): stronger coupling between right ventral striatum and anterior DLPFC in the social condition for sharp resource depletion, with a trend toward negative connectivity in the nonsocial condition

**Effect sizes:**

- r = 0.49 (social comparison weight vs post-depletion increase in harvesting, n = 24). McFadden pseudo-R-squared, social condition: social .1681, nonsocial .1546, RW .1066, FS .1622, null 0; nonsocial condition: social .0688, nonsocial .0762, RW .0614, FS .0694, null 0. BMS exceedance probabilities, social condition: social .4952, RW .2720, nonsocial .1053, FS .0981, null .0293; nonsocial condition: nonsocial .3170, RW .3040, social .2312, null .0884, FS .0594. Model frequencies, social condition: social .2802, RW .2357, nonsocial .1804, FS .1769, null .1268; nonsocial condition: nonsocial .2358, RW .2333, social .2159, null .1662, FS .1489. Balanced accuracy: nonsocial model .6138, social model .5929, FS .5, RW .3863. LME betas on BIC (Table 3): Social x Condition beta = -13.9 (SE 4.53), Fehr-Schmidt x Condition beta = -14.6 (SE 4.53), RW x Condition beta = -9.46 (SE 4.53), Nonsocial x Condition beta = -3.29 (SE 4.53), Condition beta = -22.8 (SE 9.34). Aggregate and per-observation BIC as listed in main_result. No Cohen's d, eta-squared or standardized effect sizes are reported for any of the behavioral or fMRI ANOVAs/t-tests; those are given as F and t statistics only.

### Source and target

| Role | Coded value |
|---|---|
| Source type | joint - self and other (two anonymous co-players) in the social condition; self and world (fish migration to neighboring lakes) in the nonsocial condition [joint; social + non-social] |
| Source content | joint - outcomes; own monetary payoff combined with the co-players' catches (social comparison: own payoff minus mean payoff of others) in the social condition, and own payoff combined with resource outflow relative to a sustainable catch in the nonsocial condition [joint; social + non-social] |
| Target type | self / world - the expected value of the participant's own harvesting options within the shared (or private) resource pool; the co-players themselves are never modeled as targets (no representation of partner traits, intentions or policies) [non-social] |
| Target content | action/policy - subjective expected value Q of each of the three net sizes, updated by a socially weighted reward prediction error [non-social] |

## Algorithmic level

**Winning model:** Social learning model (social condition): fictive-update Rescorla-Wagner with softmax, Q_t(i) = Q_t-1(i) + alpha*(R_i, t - Q_t-1(i)) applied to chosen AND unchosen options, where R_i, t = (1 - theta_s)*OwnPayoff_i, t + theta_s*(OwnPayoff_i, t - mean OthersPayoff_t); 3 free parameters (alpha, beta, theta_s); Q_0 fixed from empirical first-trial choice frequencies x 4. In the nonsocial condition the winner was the structurally matched sustainable nonsocial model (alpha, beta, theta_n; SustComp = -|SustainableCatch - OwnPayoff - Outflow|), but it was statistically indistinguishable from a vanilla 2-parameter Rescorla-Wagner model.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner delta-rule reinforcement learning with fictive/counterfactual updating of unchosen options and a softmax choice rule; the reward term is a convex combination of own payoff and a social comparison (or sustainability) term

**Class:** Prediction error learning with a socially modulated reinforcement signal; value-based action selection incorporating social-comparison/inequity-based utility

**MB / MF / Bayesian:** MF (model-free delta-rule RL; fictive updating of unchosen options uses counterfactual payoffs rather than a learned transition/state model, and social information enters through the reward function rather than a model of the partners' minds)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha - learning rate, constrained to [0,1], fitted per participant; reported to vary greatly across participants and model types (Figure S3 plot only, no numeric mean given). beta - inverse temperature (softmax choice sensitivity), constrained to [0, inf]; reported as fairly homogeneous across subjects and models at beta ~ 1.5. theta_s [S] - social comparison weight, [0,1], social learning model (numeric mean only in Figure S3 plot; text states it was higher in the social condition). theta_n - sustainability weight, [0,1], sustainable nonsocial model (numeric mean only in Figure S3; higher in the nonsocial condition). delta+ [S] and delta- [S] - advantageous and disadvantageous inequality coefficients, [0,1], Fehr-Schmidt model only (numeric means only in Figure S3). xi [S] - hybrid weight on nonsocial vs social RPE, [0,1]: 0.26 +/- .07 (social condition), 0.61 +/- .06 (nonsocial condition), s.e.m. Q_0(i) - initial expected values, fixed (not free): 4 x empirical first-trial choice frequency per net size.

**Update rule (LLM generated):**

$$
Q_t(i) = Q_{t-1}(i) + \alpha (R_{i,t} - Q_{t-1}(i))
$$

**Social term (LLM generated):**

```text
R_{i, t} = (1 − θ_s)·OwnPayoff_{i, t} + θ_s·SocComp_{i, t} (Eq. 3), SocComp_{i, t} = OwnPayoff_{i, t} − ⟨OthersPayoff_t⟩ (Eq. 4) (Methods, p. 5); nonsocial condition analogue: R_{i, t} = (1 − θ_n)·OwnPayoff_{i, t} + θ_n·SustComp_{i, t}
```

**Social parameter(s):** theta_s - the social comparison weight, the proportion of the trial reinforcement contributed by the participant's payoff relative to the two other players (SocComp = OwnPayoff - mean OthersPayoff) rather than by the absolute own payoff; higher theta_s means the reinforcement signal, and therefore the RPE that drives learning, tracks relative standing against the co-harvesters. In the Fehr-Schmidt variant the social parameters are delta+ and delta-, weighting advantageous and disadvantageous inequality separately.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Null (baseline) | uniform random choice, no learning (predicts 1/3 per option) | 1 | aggregate BIC 5412.5 (social) / 6456.6 (nonsocial); exceedance probability .0293 / .0884; per-observation BIC 2.242 |
| Social learning model | Rescorla-Wagner with fictive updating + softmax; reward = (1-theta_s)*own payoff + theta_s*(own payoff - mean others' payoff) | 3 | aggregate BIC 4895.0 (social) / 6247.1 (nonsocial); exceedance probability .4952 / .2312; McFadden pseudo-R-squared .1681 / .0688; per-observation BIC 2.075 (s.d. 0.265); WINNER in the social condition |
| Sustainable nonsocial learning model | Rescorla-Wagner with fictive updating + softmax; reward = (1-theta_n)*own payoff + theta_n*(-\|SustainableCatch - own payoff - outflow\|) | 3 | aggregate BIC 5104.2 (social) / 6208.1 (nonsocial); exceedance probability .1053 / .3170; McFadden pseudo-R-squared .1546 / .0762; per-observation BIC 2.080 (s.d. 0.235); WINNER in the nonsocial condition but not distinguishable from RW |
| Rescorla-Wagner (vanilla, own payoff only) | Rescorla-Wagner with fictive updating + softmax; reward = own payoff (nested special case with theta = 0) | 2 | aggregate BIC 4957.0 (social) / 6208.9 (nonsocial); exceedance probability .2720 / .3040; McFadden pseudo-R-squared .1066 / .0614 |
| Fehr-Schmidt inequity aversion | Rescorla-Wagner with fictive updating + softmax; reward = (1-theta_s)*own payoff + theta_s*Fehr-Schmidt inequity-aversion utility with separate advantageous (delta+) and disadvantageous (delta-) terms | 5 | aggregate BIC 5114.7 (social) / 6512.8 (nonsocial); exceedance probability .0981 / .0594; McFadden pseudo-R-squared .1622 / .0694 |
| Hybrid sRPE/nRPE model | Rescorla-Wagner with fictive updating + softmax; reward mixes the social comparison and sustainability components via a continuous weight xi in [0,1] | not stated in the paper (at least 4: alpha, beta, xi and a component weight) | aggregate BIC 5269.5 (social) / 6159.2 (nonsocial); fitted xi = 0.26 +/- .07 (social) vs 0.61 +/- .06 (nonsocial). The authors describe this fit as worse than both competitors, which holds in the social condition but is contradicted by their own nonsocial number - see concerns |

**Comparison metric:** BIC (per observation and aggregated within condition, with Kass & Raftery BIC-based Bayes factor thresholds of 2 and 10); random-effects Bayesian model selection (model frequency and exceedance probability, Stephan et al. 2009 / VBA); McFadden pseudo-R-squared; balanced accuracy; cross-fitting of each model to the incongruent condition; linear mixed-effects model and mixed ANOVA on BIC scores with Model Type x Condition interaction; model recovery confusion matrix (Table 5)

**Fitting method:** individual-level-fit by maximum likelihood, optimized in MATLAB 9.2 with fmincon (interior-point and SQP) plus six Global Optimization Toolbox algorithms (GlobalSearch, MultiStart, patternsearch, particleswarm, simulannealbnd, ga); fmincon and GlobalSearch together supplied 93% of the best-fitting parameter sets. Group-level random-effects Bayesian model selection applied on top of the individual fits.

**Fitted data:** choice behavior (trial-by-trial net-size choices); the fitted models were then used to generate latent variables (sRPE, nRPE, social comparison and sustainability components) that entered the fMRI GLM as parametric regressors

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Partial |
| 6. Check model recovery | Yes |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors derived from the fitted RL models) within a univariate GLM in SPM12, combined with anatomical/meta-analytic ROI analyses (MarsBaR) and a supplementary PPI analysis (right ventral striatum seed)

**Analysis type:** both

**Contrasts:**

- Sharp resource depletion (6 fish removed by others or by migration) vs moderate depletion (2-4 fish): whole-brain clusters reported in Table S2
- ventral striatum ROI main effect of CPR decrease F(1,86) = 10.06
- Condition main effect on ventral striatal response (social < nonsocial): F(1,86) = 5.62
- Condition x CPR decrease interaction not supported, F(1,86) = 2.44
- Feedback event parametrically modulated by fish stock remaining in the lake: ventral striatum activity negatively correlated with CPR depletion (positively with remaining stock)
- Feedback event parametrically modulated by social RPE (sRPE): ventral striatum ROI in the social group t(21) = 2.19
- nonsocial group t(23) = 1.52 (no evidence)
- social > nonsocial group difference t = 1.97 (P = .062)
- Feedback event parametrically modulated by nonsocial RPE (nRPE): ventral striatum ROI in the nonsocial group t = 2.04 (P = .053)
- nonsocial > social group difference t = 2.79
- Same RPE modulators in the vmPFC ROI: no evidence in either group (t = 1.06 to 1.80)
- PPI, right ventral striatum seed, sharp < moderate depletion: stronger ventral striatum-anterior DLPFC connectivity in the social condition (supplement Figure S4)

**Key regions:** Ventral striatum deactivates to sharp depletion of the resource, and the sign of its relation to preservation behavior reverses between shared and private resources; social prediction error is tracked in the ventral striatum in the social condition and nonsocial (sustainability) prediction error in the private condition; no RPE encoding found in vmPFC; supplementary PPI shows stronger right ventral striatum-anterior DLPFC coupling in the social condition. Whole-brain contrast of moderate > sharp depletion additionally implicates bilateral middle frontal gyrus, superior/inferior parietal cortex and cerebellum.

**Regions, atlas parcels of the reported peaks (LLM generated):** STS, vmPFC, dlPFC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| Superior temporal gyrus (BA42) | 66 | -31 | 22 |
| Postcentral gyrus (BA43) | 51 | -13 | 19 |
| Middle frontal gyrus (BA46) | -48 | 23 | 31 |
| Cerebellum | 42 | -67 | -41 |
| Cerebellum | -36 | -73 | -47 |
| Middle frontal gyrus (BA9) | 48 | 29 | 31 |
| Ventral striatum | -12 | 2 | -8 |
| Superior parietal lobule (BA7) | -33 | -52 | 49 |
| Ventral striatum | 9 | 5 | -5 |
| Inferior parietal lobule (BA40) | 42 | -43 | 46 |
| Superior frontal gyrus (BA10) | -30 | 59 | 10 |
| Cuneus (BA17) | 15 | -88 | 4 |
| Middle frontal gyrus (BA6) | 30 | 17 | 58 |
| Middle frontal gyrus (BA6) | -24 | 17 | 61 |
| Middle occipital gyrus (BA18) | -24 | -85 | -5 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3T Siemens Magnetom Verio) plus behavioral; two supporting behavioral-only studies reported in the supplement

**Population:** Healthy adult university students (no history of drug abuse, head trauma, neurological or psychiatric illness) (18-32 years (mean 23.4) in the fMRI sample; 18-28 years (mean 21.8) in the supplementary pilot behavioral sample)

**Sample size:** N=50 healthy right-handed students scanned (aged 18-32, mean 23.4 years, 26 female), randomly assigned to social (N=24) or nonsocial (N=26) condition; after exclusions (3 for head motion >3 mm, 1 for misunderstanding the instructions and a high error rate) N=22 social and N=24 nonsocial entered the fMRI analyses. Sample size was chosen for ~80% power assuming Cohen's d = 0.7. Supporting studies reported only in the supplement and not computationally modeled: pilot behavioral study N=24 (aged 18-28, mean 21.8, 9 female, social/interactive only, 20 sessions) and a separate behavioral study N=37 (19 social, 18 nonsocial).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- Similar to other standard behavioral games that allow unambiguous inferences, participants in our study act fully anonymously and independently of each other
- they are given no opportunity to discuss the situation or to change the institutional rules, however these opportunities might exist in real-life situations and could also provide a way of avoiding the depletion of the resource
- although participants had reasons to believe that they could interact with opponents in a temporally delayed fashion, the ecological validity of this approach has not been thoroughly tested
- more studies are needed to verify our neuroimaging results using real interaction play and to investigate the strategic aspects of CPR depletion
- our model of social comparison assumes that receiving more than the competitors is perceived as a positive reward, although on average this assumption leads to a good description of the overall results, there might be an individual difference in social preferences, which the model cannot account for
- follow-up studies will help to examine alternative interpretations of the activity of the ventral striatum observed in our study, e.g. as a neural correlate of the perceived violation of warm glow preferences or of the altruistic norm by others
- because our study was designed to probe the modulation of learning processes under different social contexts, we were not able to assess the putative involvement of mentalizing areas
- such schemes were troublesome to incorporate simultaneously in our study because treatments were between subjects, and participants' responses were limited to numerical choices
- further studies and different behavioral paradigms will be needed to identify the role of these regions in competitive overexploitation of common resources in different social contexts
- (supplement) this raises the question of whether the validity of the main behavioral results is restricted to participants exposed to highly competitive players

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: partly; context: partly |
| Algorithmic | structural; source |
| Neural | shared |

## Fields flagged low or medium confidence

- winning_model - MEDIUM: the winner is condition-dependent. The social learning model won only in the social condition; in the nonsocial condition the sustainable nonsocial model won but was statistically tied with vanilla Rescorla-Wagner, so 'winning model' for the nonsocial half is effectively ambiguous. | model_params - LOW for numeric values: only beta (~1.5) is given numerically in the text and xi numerically for the hybrid model; alpha, theta_s, theta_n, delta+ and delta- appear only as plotted distributions in Figure S3, so no fitted means could be extracted. | all_models_tested n_params - LOW for the null model (Table 1 lists N, implying 1 free parameter for a fixed uniform 1/3 policy, never defined) and for the hybrid model (parameter count never stated). | effect_size - MEDIUM: the paper reports F and t statistics with no standardized effect sizes for any behavioral or neural test; only the r = 0.49 correlation, the model-fit indices and the LME betas are extractable. | model_mb_mf - MEDIUM: inferred, not stated. The update rule is a delta rule with counterfactual updating of unchosen options and no learned transition/state model, so it is model-free in the standard sense, though the fictive updating requires knowledge of the payoff structure. | learning_mode target classification - MEDIUM: the learned quantity is the value of the participant's own actions; the co-players enter only through the reward function, so the target is coded as self/world (action value) rather than 'other', which is a judgment call for a study that is nonetheless clearly about social influence on learning. | analysis_type - HIGH but note the mixture: whole-brain results exist only for the sharp vs moderate depletion contrast (Table S2); every model-based RPE result is ROI-average only. | coordinates_peak - HIGH: taken verbatim from Table S2 of the supplement, retrieved from EuropePMC (PMC9433840) since no local supplement file exists. | number of rows - MEDIUM: see other_notes. | wc_rule5 - MEDIUM: scored Partial rather than Yes, see other_notes.

---

Study ID `d9f8cee5888f34591_s1` · [Open this study on the review website](../index.html#paper/martinezsaito2022a)
