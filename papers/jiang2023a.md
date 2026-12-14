# Jiang et al. (2023), Study 1 of 2

**Neurocomputational mechanism of real-time distributed learning on social networks**

Jiang, Y., Mi, Q., & Zhu, L. (2023). Neurocomputational mechanism of real-time distributed learning on social networks. Nature Neuroscience, 26(3), 506-516. https://doi.org/10.1038/s41593-023-01258-y

2023 · peer-reviewed journal · [DOI: 10.1038/s41593-023-01258-y](https://doi.org/10.1038/s41593-023-01258-y)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: Study 1 · [Study 2](jiang2023b.md)

Tags: fMRI · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** How does the topological structure of a social network (the degree centrality of observee and observer) modulate the error-driven process by which individuals learn from observing others' decisions, and what neurocomputational mechanism supports this network-based weighting.

**Study focus (LLM generated):** Social network learning: how the topological structure of a social network (degree centrality of the observee relative to the observer) modulates observational learning from network neighbors' choices about an unknown state of the world, and how that structure-dependent weighting is implemented in the brain (action prediction error in lateral prefrontal cortex; relative-degree signal in dorsal anterior cingulate cortex).

**Task description:** Seven participants, connected in real time over an intranet and assigned pseudorandomly to nodes of a seven-node undirected network whose structure was displayed on screen, each drew a private blue/yellow ball from a computer-selected bag (ratios 5:2 versus 2:5) and made an initial guess about which bag was selected. Over three consecutive learning stages per game, each participant sequentially observed the most recent choices of her immediate network neighbors, one neighbor at a time, and could then revise her own guess; 40 games with different network structures and private-signal configurations were played, with payment based on the accuracy of 30 randomly selected decisions and no trial-by-trial accuracy feedback.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | other/group; the observed binary choices (actions) of one's immediate neighbors on a social network, weighted by their network degree centrality |
| Target (learns about) | world; which of two bags (the unknown binary state of the environment) the computer selected |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (Stage 1 learning rate), β (relative-degree-scaled learning rate, Stages 2-3), γ (initial belief), λ (softmax inverse temperature) |
| Y, fit to | choice behavior (binary bag choices at the initial guess and at each of the three reassessment stages); reaction times and choice consensus/accuracy were used to validate the winning model but were not fit |

## Computational level

**Players:** Multi-agent (groups of seven real human participants playing the same game simultaneously from their respective network locations via an intranet), asymmetric by network position; each participant observes only her immediate neighbors (1-6 targets depending on node degree). One member of each group was scanned; the other six were behavioral participants in an adjacent room.

**Agent constellation:** Network

**Topic (LLM generated):** Groups, identity and social structure; Norms, conformity and collective influence; Advice, instruction and communicated information; Social networks; Social transmission and cascades; Social cue integration

**Agent goal:**

- Prediction: Predicting each observed neighbor's choice (blue versus yellow bag), with the action prediction error between the observed and expected action driving belief updating.
- Inference: Inferring which of two bags (the unknown binary state common to all seven players) the computer selected, from one's private ball draw and neighbors' sequentially revealed choices across three stages.
- Evaluation: Evaluating the relative informativeness of each neighbor's observation by weighting the learning rate with the neighbor's degree centrality relative to the observer's total local degree in stages 2 and 3.

**Partner type:** human (Groups of seven real participants played simultaneously over an intranet from their respective network nodes; participants were truthfully instructed about who could see whose decisions.)

**Setting:** lab

**Stimuli:** Seven-node network sociograms (nodes and edges rendered with a force-directed layout, observer's own node marked in red), a privately drawn blue or yellow ball, and neighbors' binary bag choices displayed sequentially in clockwise order; monetary payoff based on decision accuracy.

### Main results and effect sizes

- Initial guesses were driven almost entirely by the private signal: 98.34 +/- 5.12% (mean +/- intersubject s.d.) of initial estimations matched the participant's own private signal.
- Within-network consensus grew across learning stages, from 61.21 +/- 1.29% (mean +/- intergroup s.d.) at the initial guess to 88.10 +/- 3.03% at the final (S3) decision.
- Mixed-effects logistic regression: the probability of revising one's decision increased with both the unweighted sum of neighbors' observations and the neighbor-degree(ND)-weighted sum of observations (orthogonalized against the unweighted regressor) in S2 and S3, but the ND-weighted regressor added no explanatory power in S1 (exact coefficients are given only in Supplementary Table 1, which was not accessible).
- Susceptibility to social observations decreased with the observer's own degree: the OD x ND-weighted-sum interaction was negative in S2 and S3, but not in S1 (coefficients in Supplementary Table 1, not accessible).
- The DeGroot learning model fit better than both alternatives in-sample (aggregated BIC: DeGroot = 20,407.41; Baseline = 22,827.97; Bayesian = 23,755.10) and had higher out-of-sample five-fold cross-validated prediction accuracy in S2 and S3 (no accuracy percentages given in the main text).
- Model-derived and model-free estimates agreed across participants: individual BIC advantage of DeGroot over Baseline correlated with the logistic random-effect coefficient for the ND effect (r = 0.66) and negatively with that for the OD effect (r = -0.58).
- Right lateral prefrontal cortex tracked the model-derived action prediction error at observation onsets, equivalently in all three stages (peak MNI 60, 11, 23; across-stage one-way repeated-measures ANOVA F(2,48) = 0.55, P = 0.582).
- dACC/preSMA, precuneus, bilateral anterior insula and visual cortex tracked the relative-degree (RD) value at observation onsets in S2 and S3; in an independently defined (Neurosynth 'cognitive control') dACC ROI the RD effect was absent in S1 (beta = -0.43 +/- 0.44, t(24) = -0.99) and present in S2 (beta = 2.41 +/- 0.50, t(24) = 4.85) and S3 (beta = 1.64 +/- 0.56, t(24) = 2.91); across-stage ANOVA F(2,48) = 10.65.
- A whole-brain conjunction showed dACC activity scaling positively with the neighbor's degree and negatively with the observer's total local degree in S2 and S3; the only cluster differing between S2 and S3 was in middle frontal gyrus (MNI 30, 5, 47).
- Across fMRI participants, the dACC sensitivity to RD in S2/S3 relative to S1 predicted the behaviorally estimated learning-rate difference (beta - alpha): Pearson r = 0.62 overall; r = 0.52 for S2 and r = 0.56 for S3 separately.
- VMPFC tracked the updated belief expectation E_new at observation onsets across all three stages (peak MNI -9, 44, -10; across-stage ANOVA F(2,48) = 2.33, P = 0.108).
- ROI PPI: functional coupling between the independent dACC ROI and the VMPFC increased in S2/S3 relative to S1 (beta = 0.10 +/- 0.02, t(24) = 4.41), with no S2 versus S3 difference (beta = 0.03 +/- 0.02, t(24) = 1.35).
- At decision time, OFC tracked belief expectation for the chosen option, and ACC/MPFC activity was higher for revise than stay decisions and correlated negatively with the model-derived belief change (peak MNI -6, 44, 17).

**Effect sizes:**

- Aggregated BIC: DeGroot = 20,407.41, Baseline = 22,827.97, Bayesian = 23,755.10. Cross-subject correlations: r = 0.66 (individual BIC difference vs logistic ND effect), r = -0.58 (vs logistic OD effect), r = 0.62 (dACC RD beta difference vs learning-rate difference beta - alpha), r = 0.52 (S2), r = 0.56 (S3). Unstandardized dACC ROI regression betas: S1 = -0.43 +/- 0.44, S2 = 2.41 +/- 0.50, S3 = 1.64 +/- 0.56. PPI beta = 0.10 +/- 0.02 (S2/S3 vs S1); S2 vs S3 beta = 0.03 +/- 0.02. Descriptive percentages: 98.34 +/- 5.12% initial guesses matching private signal; consensus 61.21 +/- 1.29% to 88.10 +/- 3.03%. Only F and t statistics are given for the stage comparisons (F(2,48) = 0.55 for rLPFC aPE, F(2,48) = 10.65 for dACC RD, F(2,48) = 2.33 for VMPFC E_new); no Cohen's d, eta-squared or R-squared is reported anywhere in the main text, and the logistic regression coefficients are reported only in Supplementary Table 1, which was not accessible.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (multiple network neighbors, real human peers playing simultaneously) / group; the network structure itself (social structure) acts as a modulator of the source weighting rather than as a separate source [social] |
| Source content | action/policy - the neighbor's most recent binary choice between the two candidate bags (in S1 this reflects the neighbor's private signal only; in S2 and S3 it additionally reflects what the neighbor has learned from her own neighbors, i.e. secondhand information) [social] |
| Target type | world - which of two bags (states of the environment) the computer selected; the state is common to all seven players [non-social] |
| Target content | state (world state) - belief expectation E about the underlying blue/yellow bag [non-social] |

## Algorithmic level

**Winning model:** DeGroot learning model: delta-rule update of belief expectation driven by an action prediction error, with a baseline learning rate alpha in S1 and a learning rate beta scaled by relative degree RD in S2 and S3, plus initial-belief parameter gamma and softmax inverse temperature lambda (4 free parameters). S1: E_new(B) = E_old(B) + alpha*[B_k - E_old(B)]. S2/S3: E_new(B) = E_old(B) + beta*RD_k*[B_k - E_old(B)], where RD = observee's degree centrality / total local degree of the observer and all her direct neighbors, and B_k = +1 if the observee chose blue, -1 otherwise. Choice probability P(A = B) = 1 / (1 + exp(-lambda*E(B))).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner / delta-rule error-driven update (DeGroot naive-learning weighting embedded in the learning rate) with softmax choice rule

**Class:** prediction error learning (observational / action-imitation learning) with a dynamically weighted learning rate; social-structural filtering of information sources

**MB / MF / Bayesian:** MF (error-driven, Markovian delta-rule update of belief expectation from observed actions; no forward model of others' inference). The learning rate is scaled by an exogenously given social-network statistic (relative degree), so structure enters as a modulator rather than as a learned generative model. The losing Bayesian competitors were fully model-based (recursive inference over what each network member could have observed).

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha - baseline learning rate applied to action prediction errors in Stage 1; beta [S] - learning rate in Stages 2 and 3, multiplied by the relative degree RD of the observee; RD [S] - relative degree, the observee's degree centrality divided by the total local degree of the observer and all her direct neighbors (computed from the network, not a free parameter); gamma - free parameter determining the belief at the start of Stage 1; lambda - softmax inverse temperature. Four free parameters in total (alpha, beta, gamma, lambda). Mean fitted parameter values are reported only in Supplementary Table 2, which was not accessible; no fitted values appear in the main text.

**Update rule (LLM generated):**

```text
S1: E^k_{i,1}(B) = E^{k−1}_{i,1}(B) + α[B^k_{i,1} − E^{k−1}_{i,1}(B)], E^k_{i,1}(Y) = E^{k−1}_{i,1}(Y) + α[Y^k_{i,1} − E^{k−1}_{i,1}(Y)]; S2 and S3: E^k_{i, s}(B) = E^{k−1}_{i, s}(B) + β × RD^k_{i, s} × [B^k_{i, s} − E^{k−1}_{i, s}(B)], E^k_{i, s}(Y) = E^{k−1}_{i, s}(Y) + β × RD^k_{i, s} × [Y^k_{i, s} − E^{k−1}_{i, s}(Y)], s = 2 or 3; choice: P(A_{i, s} = B) = 1 / (1 + exp(−λ E^{kmax}_{i, s}(B))) (Methods, 'DeGroot learning model'; also Fig. 2b)
```

**Social term (LLM generated):**

```text
β × RD^k_{i, s} × [B^k_{i, s} − E^{k−1}_{i, s}(B)], where B^k_{i, s} = 1 if the observed neighbour (observee) selects blue and −1 otherwise, and RD^k_{i, s} is 'the relative degree, defined as the degree centrality of the observee k relative to the total local degree of agent i' (Methods, 'DeGroot learning model'); the aPE B^k − E^{k−1}(B) is an action prediction error on the neighbour's observed choice
```

**Social parameter(s):** beta [S] together with RD [S]: the Stage 2/3 learning rate is the product of a free learning-rate parameter and the relative degree centrality of the observee with respect to the observer's local neighborhood, so the strength of learning from any given neighbor is set by that neighbor's social-network prominence relative to the observer's own. beta = 0 corresponds to no degree-modulated learning; the difference beta - alpha indexes the degree-modulation effect and correlated with dACC sensitivity to RD (r = 0.62).

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| DeGroot learning model (winning) | delta-rule error-driven update with relative-degree-scaled learning rate in S2/S3 + softmax | 4 | BIC, five-fold cross-validated out-of-sample prediction accuracy, Bayesian model selection exceedance probability |
| Baseline action-imitation learning model (no degree modulation, constant learning rate across stages) | delta-rule error-driven update + softmax | 3 | same |
| Baseline Bayesian learning model (recursive rational inference over the 2^7 private-signal vectors; deterministic assumption about others' choices) | Bayesian belief updating (non-Markovian recursive inference) + softmax | not reported in main text | same |
| Noisy Bayesian learning model (probability of a neighbor's action proportional to her posterior) | Bayesian belief updating + softmax | not reported in main text | same |
| 18 alternative DeGroot variants (results in Supplementary Table 4, not accessible): (1.1-1.5) relative eigenvector centrality, betweenness, closeness, 1 - constraint, node-level clustering coefficient substituted for relative degree; (2.1-2.4) alternative degree normalizations (non-normalized observee degree; observee/observer degree ratio; denominator excluding the observer's own degree; denominator using unique connections in the local neighborhood); (3.1-3.3) degree modulation applied in all three stages, in S2 only, or in S3 only; (4.1-4.2) a single learning rate common to all stages, or a separate learning rate per stage; (5.1-5.4) learning only from the most-connected (MC) neighbor when better connected than the observer, from the MC neighbor regardless, MC weighting by the MC/observer degree ratio, or separate learning rates for MC and non-MC neighbors | delta-rule error-driven update variants | 3-5 depending on variant; exact counts only in Supplementary Table 4, not accessible | same |

**Comparison metric:** BIC on in-sample fit (individual-level and network-level), out-of-sample prediction accuracy from a five-fold cross-validation with 1,000 random groupings, and random-effects Bayesian model selection (model frequency and exceedance probability) computed with the VBA toolbox

**Fitting method:** individual-level-fit (maximum likelihood estimation by grid search over parameters, pooling a participant's choices across all 40 games); additionally network-level-fit (pooling participants within each game to allow parameters to vary across networks); model evidence for BMS obtained by variational Bayes model inversion (VBA toolbox)

**Fitted data:** choice behavior (binary bag choices at the initial guess and at each of the three reassessment stages); reaction times and choice consensus/accuracy were used to validate the winning model but were not fit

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
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** model-based fMRI (parametric regressors for aPE, RD and belief expectation at observation onsets, six GLMs), plus ROI and whole-brain psychophysiological interaction (PPI) analyses and whole-brain conjunction analyses

**Analysis type:** both

**Contrasts:**

- Parametric effect of action prediction error (aPE) at observation onsets, averaged over S1 + S2 + S3 (rLPFC), and stage-wise comparisons S1 vs S2 vs S3 (no difference)
- Parametric effect of relative degree (RD) at observation onsets, averaged over S2 + S3 (dACC/preSMA, precuneus, bilateral anterior insula, visual cortex)
- RD in S1 alone (PCC positive
- precuneus and visual cortex negative)
- S2 - S3 (only middle frontal gyrus)
- whole-brain ANOVA across S1/S2/S3 with post hoc S2 > S1 and S3 > S1
- Whole-brain conjunction: positive encoding of neighbor's degree AND negative encoding of total local degree in S2 + S3 (dACC)
- Parametric effect of updated belief expectation E_new at observation onsets, averaged over S1 + S2 + S3 (VMPFC), controlling for aPE, RD and observation order
- PPI: VMPFC seed x (S2 + S3 versus S1) coupling with the independently defined dACC ROI (beta = 0.10 +/- 0.02, t(24) = 4.41)
- At decision time: parametric effect of belief expectation for the chosen option (OFC)
- revise > stay (ACC/MPFC, precuneus, inferior parietal lobule)

**Key regions:** Right lateral prefrontal cortex encodes the action prediction error at every learning stage; dorsal anterior cingulate cortex (extending to preSMA), precuneus and anterior insula encode the observee's degree centrality relative to the observer's local degree, but only in stages carrying secondhand information (S2, S3), not in S1; VMPFC tracks the updated belief expectation across all stages and increases its coupling with dACC in S2/S3; OFC tracks belief expectation for the chosen option and ACC/MPFC tracks the tendency to revise at decision time; in S1 the PCC, precuneus and visual cortex instead track degree-centrality components.

**Regions, atlas parcels of the reported peaks (LLM generated):** vmPFC, dlPFC, ACC

### Peak coordinates (MNI)

| Region | x | y | z |
|---|---:|---:|---:|
| right lateral prefrontal cortex (aPE, S1+S2+S3) | 60 | 11 | 23 |
| ventromedial prefrontal cortex (updated belief expectation E_new, S1+S2+S3) | -9 | 44 | -10 |
| middle frontal gyrus (RD, S2 versus S3 paired comparison) | 30 | 5 | 47 |
| e cortex (independent Neurosynth 'cognitive control' ROI used for the RD and PPI analyses, not a peak from this dataset) | 6 | 22 | 36 |
| anterior cingulate cortex / medial prefrontal cortex (revise > stay at decision time, Extended Data Fig. 7b) | -6 | 44 | 17 |

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** fMRI (3 T Siemens Prisma; model-based fMRI, PPI, conjunction analyses) combined with real-time networked behavioral experiment and computational modeling; 209 behavioral participants of whom 25 provided usable fMRI data

**Population:** Healthy adult university students (Peking University volunteers; normal or corrected-to-normal vision, no color blindness, no history of neurological or psychiatric illness; fMRI participants all right-handed) (Mean 20.25 +/- 2.68 years for the full sample of 217; mean 20.16 +/- 1.97 years for the 31 fMRI participants. No minimum/maximum age is reported.)

**Sample size:** N = 217 healthy volunteers recruited at Peking University (127 female; mean age 20.25 +/- 2.68 years), tested in groups of seven; 31 completed the task inside the scanner (14 female; age 20.16 +/- 1.97 years) and 186 outside. N = 209 entered the behavioral analyses (6 of 186 behavioral participants excluded for insufficient choice variation (4), abnormal reaction time (1) or reported disbelief in the setup (1); 2 fMRI participants excluded from all analyses for scanning problems), and N = 25 entered the fMRI analyses (4 further fMRI participants excluded from imaging analyses for excessive motion but retained behaviorally). 40 games per participant.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- "owing to the fundamental role of degree centrality in network analyses and its close connections with a range of network characteristics, we cannot rule out the possibility that alternative network features may also affect learning"
- "Future investigation is needed to more firmly isolate and compare the potential influences of various network features at the behavioral and neural levels"
- "the network geometries included in the study were but a sample of immense possibilities in the real world, leaving open the generality and scalability of the proposed model. It is possible that the brain may follow other learning algorithms when facing a different set of networks"
- "our experiment focuses on relatively small, seven-node networks, and does not directly speak to larger, more naturalistic settings"
- "Another possible issue arises concerning the explicit display of sociograms in the behavioral task. Social animals normally do not have the graph visualization of social relationships during decision-making and usually acquire such information through a slow learning process"
- "it is also possible that the S1 activation reflects some low-level processing of the network stimuli (for example, visual processing)... Future studies need to clarify these possibilities by using more naturalistic experimental approaches that eliminate the visual display of network geometries from the behavioral learning task"
- "our experiment employed simulated networks, where connections represent routes of information transmission... in real-life situations, social connections reflect not just observability, but also social bonds, affiliation and other interpersonal ties"
- "individuals' network locations are not completely random, but tend to signal certain characteristics of the individuals (for example, extraversion, social economic status, and so on)"
- "It remains to be explored how the brain learns and represents the structure of social connections and how such representations support the dACC signaling in service of information integration"

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | shared |

## Fields flagged low or medium confidence

- model_params - MEDIUM: the four free parameters and their roles are stated explicitly in the Methods equations, but no mean fitted values appear in the main text; they are cited to Supplementary Table 2, which was not accessible. | all_models_tested - MEDIUM: the DeGroot, Baseline and two Bayesian models are fully described in the Methods, and the 18 alternative variants are described in prose, but their individual parameter counts and fit statistics are in Supplementary Table 4, which was not accessible; the free-parameter counts of the two Bayesian models are not stated anywhere in the main text. | coordinates_peak - MEDIUM: the five listed coordinates are directly stated in the text/captions (HIGH for those five), but the full cluster tables are in Supplementary Table 5, which was not accessible, so this list is certainly incomplete. | effect_size - MEDIUM: the paper reports mainly t, z and F statistics plus a few Pearson r values and raw regression betas; standardized effect sizes for the behavioral logistic regressions are only in Supplementary Table 1, not accessible. | model_mb_mf - MEDIUM: the MB/MF label is an inference from the model equations (Markovian delta rule, no forward model), not the authors' own terminology; the authors describe their model as an RL-inspired DeGroot heuristic and contrast it with Bayesian learning. | wc_rule3 - MEDIUM: extensive simulation is reported (all 853 non-isomorphic seven-node networks x 128 signal combinations simulated under three models to select stimuli, and simulated DeGroot agents shown in Fig. 2a), which precedes fitting, but no simulation of the fitted model for the purpose of checking the fitting procedure is described. | wc_rule8 - MEDIUM: model validation is via Extended Data Fig. 2 (actual versus model-predicted choice consensus and accuracy, and model-derived choice difficulty versus reaction time), which functions as a posterior predictive check but is not labeled as one. | main_result - MEDIUM for the two behavioral regression bullets: the direction and stage-specificity of the ND and OD effects are stated explicitly in the text, but the coefficients themselves are in an inaccessible supplementary table.

---

Study ID `4b2109273a80034e7_s1` · [Open this study on the review website](../index.html#paper/jiang2023a)
