# Ligneul et al. (2016), Study 2 of 2

**Dynamical representation of dominance relationships in the human rostromedial prefrontal cortex**

Ligneul, R., Obeso, I., Ruff, C. C., & Dreher, J.-C. (2016). Dynamical representation of dominance relationships in the human rostromedial prefrontal cortex. Current Biology, 26(23), 3107-3115. https://doi.org/10.1016/j.cub.2016.09.015

2016 · peer-reviewed journal · [DOI: 10.1016/j.cub.2016.09.015](https://doi.org/10.1016/j.cub.2016.09.015)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 1

Studies in this paper: [Study 1](ligneul2016a.md) · Study 2

Tags: stimulation · neural, Healthy adults, Neuroscience

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Research question (LLM generated):** Whether anodal tDCS over the rmPFC causally alters the learning and updating of social dominance representations, that is, the relative weight of victories and defeats and dominance-oriented (but not monetary reward-oriented) opponent choices.

**Study focus (LLM generated):** Social dominance / social hierarchy learning under causal perturbation: whether anodal tDCS over the rmPFC coordinates that encoded competitive prediction errors in experiment 1 changes the learning rates with which victories and defeats update opponent-specific dominance representations, and whether that change is specific to dominance-oriented rather than reward-oriented choices.

**Task description:** Participants performed a similar competitive perceptual decision task but, in each trial, first chose which of two displayed opponents (out of three per block, depicted by fractals and artificial nicknames and described as other players in the room) they wanted to compete against; outcomes were again covertly controlled to yield 33/50/66% victories per opponent. Most trials were 'spontaneous' choices with competitive feedback and no money at stake, while interleaved 'control' choices carried a monetary stake (2 CHF) but delivered no competitive feedback; half the participants received 30 min of anodal tDCS over the rmPFC and half received sham stimulation.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other/joint; the win/even/lose outcome of each chosen head-to-head competition, excluding the participant's own private accuracy information (which the winning model discards). |
| Target (learns about) | Other/dyad, and by aggregation self; each opponent's social dominance status (SDS_i), whose average across opponents (A-SDS) indexes the participant's own standing. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_victory (learning rate after victories), alpha_defeat (learning rate after defeats), β (softmax inverse temperature) |
| Y, fit to | choice behavior (which of the two offered opponents the participant chose to compete against, modeled separately for spontaneous and control trials) |

## Computational level

**Players:** Single agent (participant), multi-target (3 ostensible opponents per block, presented as other participants in the room and identified by fractals and nicknames; two of the three offered at each choice); trials are dyadic once an opponent is selected; outcomes were computer-controlled.

**Agent constellation:** Group

**Topic (LLM generated):** Groups, identity and social structure; Social exchange; Modulators and contexts of learning; Self in the social world; Social hierarchy and status; Competition; Brain stimulation; Self-efficacy and ability beliefs

**Agent goal:**

- Prediction: Predicting the probability of winning against each of three opponents (SDS_i), updated with separate learning rates for victories and defeats in the winning dual-learning-rate RL model.
- Inference: Inferring the rank of each opponent in the implicit hierarchy, shown by the increasing selection of weaker opponents in incentivized control choices.
- Action / policy: Choosing which of two displayed opponents to challenge on each trial (softmax over SDS values), separately in spontaneous dominance-oriented trials and in reward-oriented control trials.

**Partner type:** artificial (Opponents depicted by fractals and nicknames, described as other players in the room chosen anonymously; outcomes against each triplet were covertly computer-controlled to yield 33%, 50% and 66% victories.)

**Setting:** lab

**Stimuli:** Fractal images paired with artificial nicknames identifying the opponents; arrays of arrows for the perceptual judgment; win / even / lose feedback on spontaneous trials; non-informative feedback plus monetary amounts (2 CHF added to or removed from a 40 CHF endowment) on control trials.

### Main results and effect sizes

- Every participant chose the weaker of the two available opponents more often on monetarily incentivized control trials (t(1,33) = 11.0), and the same preference was present, though weaker, on spontaneous trials (t(1,33) = 4.6), indicating rapid learning of the opponents' skills. Participants explored the hierarchy more when no incentives were at stake but competitive feedback was delivered.
- Bayesian group comparison of six RL variants gave strong evidence for a dual-learning-rate model that weighted victories and defeats differently; notably, the best model for spontaneous choices was the one that IGNORED the participant's own private response-correctness information, so learning relied only on information jointly available to both members of the dyad.
- The learning asymmetries (alpha_victory minus alpha_defeat) estimated from spontaneous and from control choices were uncorrelated (r = -0.12), which the authors take as evidence that dominance learning differed from reward-based learning in the task.
- Choices were less stochastic (higher inverse temperature) when a monetary incentive was at stake than on spontaneous trials (paired t(1,33) = 3.97); tDCS did not affect this parameter (main effect F(1,29) = 0; interaction with trial type F(1,29) = 1.67).
- A three-way interaction of stimulation, trial type and learning-rate valence was significant (F(1,29) = 6.96). Split by trial type, anodal rmPFC tDCS produced a significant stimulation x valence interaction on spontaneous trials (F(1,29) = 13.5), raising the weight of victories and lowering the weight of defeats, but had no effect on control trials (stimulation x valence F(1,29) = 0.01; main effect F(1,29) = 0.01). Gender did not affect spontaneous learning rates (F(1,29) = 0.01) and did not interact with the tDCS effect (F(1,29) = 0.3).
- Learning asymmetry (corrected for tDCS effects) correlated with the internal locus of control scale across participants (r = 0.41): participants with a higher sense of control weighted victories more and defeats less.
- Modeled SDS_i values were higher in the tDCS group (t(1,32) = 2.77). The influence of the averaged dominance status (A-SDS) on the propensity to select the weaker opponent interacted with stimulation (F(3,87) = 3.2), being present in the tDCS group (F(3,42) = 3.6; linear trend F(1,14) = 11.5) but not in the sham group (F(3,42) = 0.5).
- The difference in weak-opponent selection between the highest and lowest A-SDS quartiles correlated with the degree of learning-rate asymmetry (r = 0.37).

**Effect sizes:**

- The paper reports test statistics rather than standardized effect sizes for its ANOVA results. Correlations reported in the main text: r = -0.12 (learning asymmetry on spontaneous versus control choices, non-significant); r = 0.41 (learning asymmetry x internal locus of control); r = 0.37 (A-SDS-related change in weak-opponent selection x learning asymmetry). All other results are given as t or F statistics (t(1,33) = 11.0; t(1,33) = 4.6; t(1,33) = 3.97; t(1,32) = 2.77; F(1,29) = 6.96; F(1,29) = 13.5; F(3,87) = 3.2; F(3,42) = 3.6; F(1,14) = 11.5). No Cohen's d, eta-squared, R-squared or odds ratios are reported. Exceedance probabilities for the model comparison are in Figure S2 / Table S3, which are not accessible.

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (each of three opponents per block), jointly with self -> **joint** (the outcome is produced by the participant and the opponent together; the winning model deliberately ignored the participant's own private accuracy information, so learning rested only on information jointly available to both members of the dyad) [social] |
| Source content | outcome (competitive win / even / defeat) -> **joint** [social] |
| Target type | other (each specific opponent i), and by aggregation the self (the averaged dominance status A-SDS across opponents was used as an estimate of the participant's own dominance) -> **joint** [social] |
| Target content | state (relational state; the opponent's social dominance status SDS_i, and its average A-SDS as an index of one's own standing) -> **joint** [social] |

## Algorithmic level

**Winning model:** Dual-learning-rate Rescorla-Wagner with softmax choice, ignoring self-performance information: SDS_i(t+1) = SDS_i(t) + alpha * (R - SDS_i(t)) with separate alpha for victories and defeats (R = 1 victory, 0.5 even, 0 defeat), and p(i) = exp(beta * SDS_i) / [exp(beta * SDS_i) + exp(beta * SDS_j)]. Three free parameters: alpha_victory, alpha_defeat, beta. Selected for spontaneous choices by Bayesian group comparison (highest exceedance probability).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner (delta-rule value updating) with softmax action selection

**Class:** Prediction error learning with valence-asymmetric updating, feeding value-based (probabilistic) choice between social partners

**MB / MF / Bayesian:** MF (model-free delta-rule value updating with softmax choice)

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_victory [S] and alpha_defeat [S] (valence-specific learning rates for updating the opponent-specific social dominance status SDS_i, constrained between 0 and 1); beta (softmax inverse temperature governing the probability of choosing opponent i over opponent j, beta in R). Parameters were estimated separately for spontaneous and for control choices. Mean fitted values are NOT reported in the main text (they are in Figure 5C / Figure S3A and Table S3, which are in the inaccessible supplement); the main text reports only that beta was larger for control than for spontaneous choices and that anodal tDCS made alpha_victory exceed alpha_defeat on spontaneous trials. Derived quantities: SDS_i, and A-SDS (the average of SDS_i across opponents, an index of the participant's own dominance, computed from the control-trial parameters).

**Update rule (LLM generated):**

$$
SDS_i(t+1) = SDS_i(t) + \alpha \cdot (R - SDS_i(t))
$$

**Social term (LLM generated):**

$$
SDS_i(t+1) = SDS_i(t) + \alpha \cdot (R - SDS_i(t))
$$

**Social parameter(s):** alpha_victory and alpha_defeat: the separate learning rates with which social victories and social defeats update the opponent-specific social dominance status. Their difference (alpha_victory minus alpha_defeat) is the paper's key social index of learning asymmetry: it was shifted toward victories by anodal rmPFC tDCS on spontaneous (dominance-relevant) trials only, it correlated with internal locus of control (r = 0.41), and it was uncorrelated with the corresponding asymmetry for monetary control trials (r = -0.12). SDS_i itself is the dyadic social value being learned, and A-SDS is its self-referential aggregate.

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Single learning rate, no self-performance monitoring | Rescorla-Wagner + softmax | 2 | Bayesian group comparison (exceedance probability); values in Figure S2 / Table S3, not accessible |
| Dual learning rate (victory / defeat), no self-performance monitoring - WINNING MODEL for spontaneous choices | Rescorla-Wagner + softmax | 3 | Bayesian group comparison (exceedance probability); values in Figure S2 / Table S3, not accessible |
| Single learning rate, self-performance monitoring of accuracy | Rescorla-Wagner + softmax |   | Bayesian group comparison (exceedance probability); parameter count and values in Figure S2 / Table S3, not accessible |
| Dual learning rate, self-performance monitoring of accuracy | Rescorla-Wagner + softmax |   | Bayesian group comparison (exceedance probability); parameter count and values in Figure S2 / Table S3, not accessible |
| Single learning rate, self-performance monitoring of accuracy and response speed | Rescorla-Wagner + softmax |   | Bayesian group comparison (exceedance probability); parameter count and values in Figure S2 / Table S3, not accessible |
| Dual learning rate, self-performance monitoring of accuracy and response speed | Rescorla-Wagner + softmax |   | Bayesian group comparison (exceedance probability); parameter count and values in Figure S2 / Table S3, not accessible |

**Comparison metric:** Bayesian group comparison of alternative RL models using exceedance probability (Figure S2; Table S3). For each trial type, only the model with the highest exceedance probability was analyzed further. The numerical exceedance probabilities are in the supplement and were not accessible.

**Fitting method:** individual-level-fit followed by random-effects Bayesian model comparison at the group level (exceedance probability). The estimation procedure itself (maximum likelihood versus hierarchical Bayesian, priors, optimization routine) is not stated in the main text; it is deferred to the Supplemental Experimental Procedures, which are not accessible.

**Fitted data:** choice behavior (which of the two offered opponents the participant chose to compete against, modeled separately for spontaneous and control trials)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Yes |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Yes |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** none (no neuroimaging in this experiment; tDCS only)

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A (no neuroimaging in this experiment). The behavioral design contrasts anodal rmPFC tDCS versus sham, crossed with trial type (spontaneous, dominance-relevant versus control, monetary) and learning-rate valence (victory versus defeat).

**Key regions:** N/A for imaging. The tDCS anode was placed over the rmPFC, targeted at the coordinates that best encoded competitive prediction errors in experiment 1 (the rmPFC cluster shown in Figures 3A and 3B, peak MNI [6, 59, 10]), with the reference electrode on the vertex.

### Peak coordinates (MNI)

N/A (no neuroimaging). The stimulation target was the rmPFC cluster identified in experiment 1 at MNI [6, 59, 10]; the paper does not report separate stimulation-site coordinates or electric field modeling in the main text.

## Study methodology, limitations and future directions

**Field of study:** Neuroscience

**Method:** behavioral with transcranial direct current stimulation (anodal tDCS over rmPFC versus sham; anode over rmPFC, reference electrode on the vertex, 30 min of stimulation versus 30 s in the sham group)

**Population:** Healthy adults (mixed gender; 17 of 34 male) (Mean 22.1 years; the age range is not reported in the main text)

**Sample size:** N = 34 healthy participants (mean age 22.1 years; 17 males), split between an anodal rmPFC tDCS group and a sham group. The paper does not state the number per group in the main text. Degrees of freedom are inconsistent across analyses: the behavioral t tests use t(1,33), implying 34 participants; the between-group comparison of modeled SDS_i uses t(1,32), consistent with 34 in two groups; but the stimulation ANOVAs use F(1,29) and the per-group analyses use F(3,42) (15 participants per group, i.e. 30 total), implying that roughly 3 to 4 participants were dropped from the stimulation analyses without explanation in the main text.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Code / repository:** not reported

**Limitations (from the paper):**

- The article has no dedicated limitations section. The Discussion notes: 'neuroimaging studies have also highlighted the importance of other brain regions in the appraisal of social rank'
- 'The amygdala has also been highlighted as a key structure for learning social hierarchies by observation [24] rather than by direct competition (as in the current experiments)'
- 'social experience may shape brain responses to competitive feedback on a much longer timescale than a single fMRI session'
- the authors also state that dominance learning here is 'distinct from the establishment of behavioral inhibition and avoidance in the course of long-term dominance relationships', and twice defer 'additional discussion of these findings' to a separate companion document.

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- all_models_tested - MEDIUM: the six variants are described only as a 3 (self-performance monitoring: none / accuracy / accuracy and response speed) x 2 (single versus dual learning rate) factorial; their individual names, equations and parameter counts are in Table S3 / Supplemental Experimental Procedures, which are not accessible. Parameter counts are given only for the two variants whose form can be read off Equations 1 and 2; the others are recorded as null rather than guessed. | winning_model n_params = 3 - MEDIUM: inferred from 'dual-learning rate' plus the softmax of Equation 2, not stated verbatim. | model_params fitted values - cannot be reported; not in the main text. | how_model_fit - MEDIUM: individual-level fitting is implied by the Bayesian group comparison and by the between-subject parameter analyses, but the estimation procedure is not stated in the main text. | sample_size - LOW/MEDIUM for the per-group N: the main text never states it, and the degrees of freedom are mutually inconsistent (see the field text). | wc_rule4 - MEDIUM: scored Yes because parameters were clearly estimated per participant and analyzed, but the estimator (MLE versus Bayesian) is never named in the main text. | wc_rule8 - MEDIUM: scored Yes on the basis of Figure 5B, which overlays observed and model-predicted choice probabilities across the three opponent pairs; the paper does not call this a posterior predictive check and reports no goodness-of-fit statistic. | effect_size - HIGH that only test statistics and three correlations are available. | learning_mode_description target 'self' component - MEDIUM: the A-SDS variable is explicitly described by the authors as 'a global estimate of subjects' own dominance', so the self-target reading is the authors' own, but SDS_i itself is opponent-specific.

---

Study ID `a95a95c67ed06052d_s2` · [Open this study on the review website](../index.html#paper/ligneul2016b)
