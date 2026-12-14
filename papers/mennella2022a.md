# Mennella et al. (2022)

**Spontaneous instrumental avoidance learning in social contexts**

Mennella, R., Bavard, S., Mentec, I., & Grèzes, J. (2022). Spontaneous instrumental avoidance learning in social contexts. *Scientific Reports*, *12*, 17528. https://doi.org/10.1038/s41598-022-22334-6

2022 · peer-reviewed journal · [DOI: 10.1038/s41598-022-22334-6](https://doi.org/10.1038/s41598-022-22334-6)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 3

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People spontaneously learned actions that placed them further from an angry individual, and their choices were best explained by a model that also updated the option they had not taken. Social threat functions as a genuine reinforcer, and learning about it uses counterfactual information rather than only experienced outcomes.

**Research question (LLM generated):** Whether angry facial displays alone can drive instrumental learning in the absence of instruction or material incentive.

**Study focus (LLM generated):** Social threat avoidance learning -- instrumental CS-avoidance learning driven by the aversive motivational value of angry facial displays, without explicit instruction or monetary incentive.

**Task description:** Participants viewed a waiting room scene with two neutral individuals and chose to sit on one of two empty chairs via button press. After their choice, one individual changed expression to angry; one response option had an 80% probability of placing the participant far from (avoidance) the angry individual, with contingencies reversing every ~25 trials.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (angry individual); social threat feedback (approach/avoidance outcome -- proximity to angry face) |
| Target (learns about) | World; action-outcome contingencies (which action maximizes spatial distance from threatening individual) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α, α_hab, β, w |
| θ, social parameter | α [S] |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), multi-target (10 face pairs; one angry individual per trial)

**Agent constellation:** Dyadic-observation (Two individuals shown are static facial-expression stimuli whose reaction (becoming angry) is a scripted, programmed contingency tied to the participant's chair choice, not a live responsive social partner; socially-framed content (avoidance of an angry face) but no live agent in the task.)

**Topic (LLM generated):** Affective, moral and prosocial learning; Social threat and fear [medium confidence]

**Agent goal:**

- Prediction: Predicting which seat choice will leave the participant far from rather than next to the angry individual, under contingencies that reverse roughly every 25 trials.
- Evaluation: Assigning subjective value to avoidance versus approach scenarios (rated 62.4 vs 25.3 on a 0-100 scale in a post-task evaluation), which predicted the probability of repeating the preceding action.
- Action / policy: Selecting the left or right free chair, with counterfactual (forgone-outcome) learning best accounting for the emerging avoidance policy, especially in participants who reported an explicit avoidance strategy.

**Partner type:** none (No interactive counterpart. The 'others' are static face stimuli of two individuals in a rendered waiting-room scene, one of whom changes to an angry expression for 500 ms after the choice.)

**Setting:** online

**Stimuli:** Photographs of faces (Radboud Faces Database), waiting room scenes, neutral and angry expressions, binary choice (left/right chair), visual analog scale for subjective evaluation

### Main results and effect sizes

- Main Results:
- Hit rate significantly above chance at group level (OR = 1.18, CI 1.14-1.23)
- Hyperbolic increase in hits across trials within blocks (OR = 1.51, CI 1.35-1.70)
- Response repetition increased after avoidance feedback (OR = 1.73, CI 1.56-1.93)
- Subjective value of feedback predicted response repetition (OR = 2.50, CI 2.09-2.98)
- Explicit strategy group showed better learning (OR = 1.25, CI 1.16-1.35)
- Counterfactual model fit better than simple model (Wilcoxon effect size = 0.37)
- Correlation between simulated and real hits: ρ = 0.82 (counterfactual model)
- Subjective value for approach scenarios correlated with learning rate α (ρ = -0.20) and w parameter (ρ = 0.33)
- Explicit strategy group had higher α (median 0.74 vs 0.50; Z = 3411, p = 0.003) and lower w (median 0.63 vs 0.78; Z = 5917, p = 0.001)

**Effect sizes:**

- Main Results:
- Hit rate significantly above chance at group level (OR = 1.18, CI 1.14-1.23)
- Hyperbolic increase in hits across trials within blocks (OR = 1.51, CI 1.35-1.70)
- Response repetition increased after avoidance feedback (OR = 1.73, CI 1.56-1.93)
- Subjective value of feedback predicted response repetition (OR = 2.50, CI 2.09-2.98)
- Explicit strategy group showed better learning (OR = 1.25, CI 1.16-1.35)
- Counterfactual model fit better than simple model (Wilcoxon effect size = 0.37)
- Correlation between simulated and real hits: ρ = 0.82 (counterfactual model)
- Subjective value for approach scenarios correlated with learning rate α (ρ = -0.20) and w parameter (ρ = 0.33)
- Explicit strategy group had higher α (median 0.74 vs 0.50; Z = 3411, p = 0.003) and lower w (median 0.63 vs 0.78; Z = 5917, p = 0.001)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (angry individual in waiting room) [social] |
| Source content | outcome (approach vs. avoidance of angry individual; proximity feedback) [social] |
| Target type | world (action-outcome contingencies in the environment) [non-social] |
| Target content | action/policy (which button press maximizes probability of avoiding the angry individual) [non-social] |

## Algorithmic level

**Winning model:** Counterfactual RL with perseverance (4 params: α, α_hab, β, w); Q(c) updated via δ = R - Q(c), unchosen updated via δ_u = (1-R) - Q(u); D = wH + (1-w)Q; softmax choice rule.

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning (counterfactual reinforcement learning)

**MB / MF / Bayesian:** MB/MF hybrid

**Learning algorithm class (LLM generated):** hybrid RL (model-free + model-based)

**Parameters** ([S] marks a social parameter):

- α (learning rate): updates Q-value for chosen (and unchosen in counterfactual model). Median: 0.50 (non-explicit group), 0.74 (explicit group) [S -- learns from socially-valenced outcomes]
- α_hab (perseverance learning rate): updates habit/perseverance value H. Median: 0.084 (non-explicit), 0.06 (explicit)
- β (inverse temperature): governs choice stochasticity in softmax. Median: 1.50 (non-explicit), 1.84 (explicit)
- w (weighting parameter): weight between perseverance (H) and instrumental (Q) value; w->1 = perseverance-driven, w->0 = goal-directed. Median: 0.78 (non-explicit), 0.63 (explicit) [S -- relates to sensitivity to social threat approach scenarios]

**Update rule (LLM generated):**

$$
Q_{t+1}(c) = Q_t(c) + \alpha  \delta _{c,t}
$$

**Social term (LLM generated):**

```text
No separate social term: the reward R in δ_{c, t} = R_{c, t} − Q_t(c) (Eq. 2) is the social approach/avoidance feedback, 'Reward coding was 1 for avoidance feedback, and 0 for approach feedback' (Methods, p. 14)
```

**Social parameter(s):** α [S] -- learning rate for updating action values based on social threat feedback (approach/avoidance of angry individual); w [S] -- weighting between instrumental value and perseverance, correlated with subjective valuation of social threat approach scenarios (ρ = 0.33, p < 0.001).

**Social parameter, fitted value:** α [S] = 0.33

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Random model | Random | 0 | log-likelihood |
| Simple RL with perseverance | Rescorla-Wagner | 4 | log-likelihood |
| Counterfactual RL with perseverance | Rescorla-Wagner | 4 | log-likelihood |

**Comparison metric:** Log-likelihood; Friedman test followed by Wilcoxon paired tests (Bonferroni corrected); Spearman correlation between simulated and real hit proportions for model validation.

**Fitting method:** individual-level-fit (parameter optimization by minimizing negative log-likelihood using Matlab's fmincon, with prior distributions as regularization)

**Fitted data:** choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | Yes |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Contrasts:**

- N/A (no neuroimaging)

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (probabilistic CS-avoidance contingencies with angry-face feedback and volatile reversals)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults (18–75)

**Sample size:** Main experiment: N = 214 (from 278 recruited; 140 female; mean age 34.9, SD 13.2, range 18-75; 60 explicit strategy, 154 non-explicit strategy). Pilot: N = 56 (from 62; 35 female; mean age 28.6, SD 10.7, range 18-61). Online via Prolific.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (Counterfactual-model parameters (higher alpha and w) correlated with more negative subjective evaluations of threat approach and were higher in participants who developed an explicit avoidance strategy.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Large proportion of individuals did not exhibit clear behavioral signs of learning on average throughout the task, limiting generalizability of conclusions concerning spontaneous avoidance learning
- absence of strong correlations between affective/personality questionnaires and behavior or model parameters constrains generalizability to pathological social avoidance
- task is "low-cost" avoidance requiring only a button press without physical effort or reward loss, limiting ecological validity for pathological avoidance which involves reward omission
- cannot fully disentangle whether appetitive (reaching safety) or aversive (escaping threat) motivation drives learning
- subjective value estimates collected post-hoc could not capture possible variation of subjective value throughout the main task.

**Future directions (from the paper):**

- One way in which future studies could shed some light on these different possible motivational influences on learning in the present task, would be to measure facial electromyographic activity from the zygomatic and the corrugator muscles, to have a trial-by-trial measure of the perceived valence during feedback phase.
- Testing the present task on clinical groups to evaluate whether the inclusion of action costs is needed to tap into pathological mechanisms of active CS-avoidance.
- Stronger evidence would be needed to reach a firm conclusion on the nature of the motivational drives (appetitive/aversive) for learning in the two groups.
- We hope to have provided some insight on some of the sources of inter-individual variability and encourage future research to explore it further.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: none |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_mb_mf: MEDIUM confidence -- authors describe counterfactual learning as akin to model-based learning but do not explicitly classify their model as MB/MF
- social_param: MEDIUM confidence -- α and w are not explicitly labeled as "social" parameters by the authors, but they are the key parameters that capture learning from socially-valenced feedback
- wc_guidelines rule 3: MEDIUM -- simulations were performed post-fitting for validation, but no pre-fitting simulation/identifiability analysis described

## Task figure

![Task figure](../task_figures/afa409a62ca362e0f.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `afa409a62ca362e0f_s1` · [Open this study on the review website](../index.html#paper/mennella2022a)
