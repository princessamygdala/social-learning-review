# Zhang et al. (2026)

**Group-Related Network Schema Guides the Learning of Social Networks (Experiment 4)**

Zhang, Y., Zhao, T., Zhang, X., Liu, Y., Jin, W., Duan, J., & Yin, J. (2026). Group-related network schema guides the learning of social networks. Journal of Experimental Psychology: General, 155(7), 1834-1848. https://doi.org/10.1037/xge0001953

2026 · peer-reviewed journal · [DOI: 10.1037/xge0001953](https://doi.org/10.1037/xge0001953)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 6

Tags: behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Study focus (LLM generated):** The representational consequence of schema-structure alignment, tested with a successor representation model of social network learning. Participants learned the same task-group-structured friendship networks under either a matching task-group label or a mismatching social-category label, and a successor representation model was fitted per participant to their memory judgments to estimate the successor discount parameter gamma, which indexes how far multistep relations (friends of friends and beyond) are integrated into the representation.

**Task description:** Participants learned only task-group-structured friendship networks, seeing each friendship pair twice across two blocks with a group-type label (task group or social category) displayed at the top of the screen, and then judged from memory whether each presented pair was a friendship. A successor representation model implemented as a reinforcement-learning update was fitted individually to each participant's judgments to estimate the successor discount parameter, which was compared between the matching and mismatching label conditions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Social structure: repeated presentation of the friendship ties of a 10-member group, under a group-type label. |
| Target (learns about) | Social structure: the group's friendship network, represented as expected discounted future co-occurrence between members, including indirect multistep relations. |
| f, model | successor representation |
| θ, social parameter | gamma |
| Y, fit to | Choice behavior: the participant's binary memory judgment ('friendship' vs. 'no relationship') for each tested pair in the test phase. Response times, the generated networks and the accuracy data were analyzed separately and were not fitted by the model. |

## Computational level

**Players:** Single agent (participant), multi-target: 10 fictional group members per network, presented under either a matching task-group label or a mismatching social-category label. No interaction with any real person.

**Agent constellation:** Network

**Topic (LLM generated):** Groups, identity and social structure; Social networks; Structure learning and generalization; Group attributes and stereotypes

**Agent goal:**

- Prediction: Predicting, for each presented pair of group members, whether they are friends, which the successor representation renders as the expected discounted future co-occurrence of the two members.
- Inference: Inferring the global structure of the ten-person friendship network, including indirect ties never shown directly (A to C via B), from repeated presentation of individual pairs.
- Simulation / planning: Integrating over multistep paths through the network, which the successor discount parameter gamma controls as a lookahead horizon: at gamma = 0 the model memorizes one-step relations only, and higher gamma values propagate each observed tie through friends-of-friends and beyond.

**Partner type:** none (The ten network members were fictional individuals represented by images and counterbalanced Han surnames; no one behaved toward the participant and there was no interaction partner.)

**Setting:** lab

**Stimuli:** As Experiment 1: stick figures with Chinese surname placeholders, group labels, and stated friendship relations, presented in PsychoPy 3.0. Only friendship pairs were shown during the learning phase in this experiment (rather than all 45 dyads), each twice across two blocks; the test phase was identical to Experiment 1.

### Main results and effect sizes

- Memory accuracy: higher when friendships were described under a task-group label (M = 86.7%, SE = 1.4%) than a social-category label (M = 80.9%, SE = 1.4%), t(39) = 4.06, Cohen's d = 0.64, 95% CI [0.32, 0.96], replicating the matching effect.
- Successor discount parameter: gamma was higher under the matching task-group label (M = 0.518, SE = 0.031) than the mismatching social-category label (M = 0.410, SE = 0.045), t(39) = 2.60, Cohen's d = 0.41, 95% CI [0.09, 0.73], indicating less multistep abstraction and more fragmented representation when schema and structure are misaligned.
- Supplement, response times: no difference between labels, t(39) = 0.18, Cohen's d = 0.03, 95% CI [-0.29, 0.35].
- Supplement, model comparison (group-level mixed-effects logistic regression, BIC): the successor representation model outperformed both a triad completion model and a community detection model at every value of gamma tested. Task-group label: triad BIC 4497, community 3839, SR ranging from 2793 (gamma = 0.1) to a minimum of 2560 (gamma = 0.7) and back up to 2707 (gamma = 0.9). Social-category label: triad 4394, community 3957, SR from 2930 (gamma = 0.1) to a minimum of 2753 (gamma = 0.7) and back up to 2886 (gamma = 0.9).
- The authors note that gamma behaves as a lookahead horizon that grows exponentially as it approaches 1, so the 0.518 vs. 0.410 difference corresponds to a larger difference in effective depth of abstraction than the raw numbers suggest.

**Effect sizes:**

- Cohen's d: 0.64 [0.32, 0.96] for memory accuracy between labels; 0.41 [0.09, 0.73] for the successor discount parameter gamma; 0.03 [-0.29, 0.35] for response times. Model comparison BIC values: 4497 / 3839 / 2560 (best SR, gamma = 0.7) under the task-group label and 4394 / 3957 / 2753 (best SR, gamma = 0.7) under the social-category label. Mean gamma 0.518 (SE 0.031) vs. 0.410 (SE 0.045). No p-values reproduced here.

### Source and target

| Role | Coded value |
|---|---|
| Source type | social structure - the set of friendship pairs of a 10-member group, each presented twice across two blocks; plus the group label as prior semantic knowledge about how such a group is typically organized. [social] |
| Source content | stimulus/state - stated friendship facts between two named individuals. There is no reward, no outcome and no action by any agent; the learning signal is the observation of a relational pair, encoded in the model as a one-hot successor observation. [social] |
| Target type | social structure - the group's friendship network, represented not as a list of dyads but as an N x N matrix of expected discounted future co-occurrence, so that indirect multistep relations are part of the target. [social] |
| Target content | state (world state) - the expected likelihood of encountering member j after member i, at one step and at multiple steps, which is the model's formalization of the network's global topology. [social] |

## Algorithmic level

**Winning model:** Successor representation (SR) model with a free successor discount parameter gamma and mixture-of-experts weights, following Son et al. (2023). Update rule: M_i <- M_i + alpha * delta, where delta = 1(j) + gamma * M_j - M_i, with 1(j) the one-hot vector marking the observed partner j, M the N x N successor matrix whose entry M_ij is the expected probability of observing member j after member i, alpha the learning rate and gamma the successor discount parameter, gamma in [0,1). Raw matrix entries (expected visit counts on a random walk) were rescaled by (1 - gamma) to give transition probabilities. Judgments were generated by a logistic choice rule f(x) = 1 / (1 + exp(-x)) applied to a weighted linear combination of representational components, p(relation) = f(beta_0 + beta_1 * SR + ...), with all weights multiplied by a scaling constant of 10 so the logistic could saturate and L2-regularized with sigma = 5 (penalty term lambda * sum_i w_i^2, lambda = 1/sigma^2). Fitted gamma: 0.518 (SE 0.031) under the matching label, 0.410 (SE 0.045) under the mismatching label.

**Family:** successor representation

**Family, as the paper names it (from the paper):** Successor representation (temporal-difference predictive representation; Dayan, 1993) with a logistic (softmax-equivalent) read-out and a mixture-of-experts linear combination of representational components.

**Class:** Relational structure learning: incremental construction of a predictive map of expected future co-occurrence, with the free discount parameter controlling how deeply indirect (multistep) relations are integrated into the representation. Competing accounts tested were heuristic schema completion (triadic closure and community detection).

**MB / MF / Bayesian:** Successor representation, which sits between model-based and model-free reinforcement learning: it caches a predictive map of expected future state occupancy (model-based-like multistep structure) but is acquired through a model-free temporal-difference update. The paper does not use the MB/MF vocabulary; the classification here follows the standard reading of Dayan (1993) and Russek et al. (2017), both of which the paper cites.

**Learning algorithm class (LLM generated):** successor representation

**Parameters** ([S] marks a social parameter):

- gamma [S in effect] - successor discount parameter, gamma in [0,1), the extent to which multistep relations are integrated; freely estimated per participant per condition; fitted means 0.518 (SE 0.031) under the matching task-group label and 0.410 (SE 0.045) under the mismatching social-category label. alpha - learning rate scaling the successor prediction error; appears in the update equation but is NOT listed among the free parameters ('Free parameters, including gamma and the mixture-of-experts weights'), and no value, prior or fixed setting for it is reported anywhere in the main text or the supplement. beta_0, beta_1, ... - mixture-of-experts weights entering the logistic read-out, estimated freely, L2-regularized with sigma = 5, multiplied by a scaling constant of 10; no fitted values are reported. NO FITTED VALUES ARE GIVEN for alpha or for any of the weights; only the two condition means of gamma are reported.

**Social parameter(s):** gamma, the successor discount parameter, is the parameter that carries the paper's social claim. It is not a social parameter by construction (the same parameter appears in nonsocial successor representation models), but here it is the quantity on which the social manipulation acts: activating a group schema that matches the learned structure raises gamma, which the authors interpret as deeper multistep abstraction and a more integrated representation of the social network. There is no parameter that separately encodes group type, schema strength, or any other social variable.

**Social parameter, fitted value:** gamma

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Successor representation model with free gamma and mixture-of-experts weights [WINNING MODEL] | Successor representation (temporal-difference predictive map) + logistic read-out |   | Fitted per participant by maximum likelihood (Nelder-Mead, logistic loss, 25 random restarts). In the group-level BIC comparison the SR model outperformed both alternatives at every gamma tested; best BIC 2560 (gamma = 0.7) under the task-group label and 2753 (gamma = 0.7) under the social-category label. |
| Triad completion schema model (inferring a tie between two people who share a mutual friend) | Heuristic local schema (triadic closure) |   | BIC 4497 (task-group label); 4394 (social-category label) |
| Community detection schema model (inferring ties among members of the same densely connected community) | Heuristic global schema (community structure) |   | BIC 3839 (task-group label); 3957 (social-category label) |

**Comparison metric:** BIC, computed at the group level with mixed-effects logistic regression across a grid of fixed gamma values (0.1-0.9), reported in Supplementary Table S1. Individual-level fits used maximum likelihood with a logistic loss function; no per-participant model comparison index is reported.

**Fitting method:** individual-level-fit by maximum likelihood: each participant's data were fitted independently with the Nelder-Mead algorithm in R's default optimizer, using a logistic loss function, with each model re-estimated 25 times from different initializations and only the highest-likelihood solution retained. Mixture-of-experts weights were L2-regularized (sigma = 5, penalty lambda = 1/sigma^2 added to the log-likelihood) and scaled by a constant factor of 10. The separate model comparison against triad completion and community detection was performed at the group level with mixed-effects logistic regression over fixed gamma values.

**Fitted data:** Choice behavior: the participant's binary memory judgment ('friendship' vs. 'no relationship') for each tested pair in the test phase. Response times, the generated networks and the accuracy data were analyzed separately and were not fitted by the model.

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
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Implementation level

**fMRI model type:** none (no neuroimaging)

**Analysis type:** N/A (no neuroimaging)

**Contrasts:**

- N/A (no neuroimaging). Behavioral and model-parameter contrasts: matching task-group label vs. mismatching social-category label on memory accuracy and on the fitted successor discount parameter gamma
- successor representation vs. triad completion vs. community detection on BIC.

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Field of study:** Psychology

**Method:** behavioral (in-lab, PsychoPy 3.0) combined with computational modeling: a successor representation model fitted individually to each participant's memory judgments in R (Nelder-Mead optimization, logistic loss, 25 restarts, L2-regularized mixture-of-experts weights), plus a group-level mixed-effects logistic regression model comparison against triad completion and community detection models. Behavioral analyses used paired t tests.

**Population:** Healthy adults, Chinese university student sample. No clinical or developmental group. (18-29 years (M = 22.15, SD = 2.47))

**Sample size:** N = 40 analyzed (41 recruited, 1 excluded for failing the attention check); 16 men and 24 women, aged 18-29 years (M = 22.15, SD = 2.47), compensated 40 RMB.

**Publication type:** peer-reviewed journal

**Preregistered:** No (the authors state explicitly: 'None of the experiments was preregistered')

**Code / repository:** not reported

**Limitations (from the paper):**

- From the paper's single Constraints on Generality statement covering all four experiments: "First, although we focused on task groups and social categories, other group types—such as intimacy groups or loosely associated aggregates (Lickel et al., 2001)—were not examined in depth, limiting the generality of the conclusions"
- "Second, the networks used in the experiments were necessarily simplified relative to real-world social networks, raising questions about ecological validity"
- "Third, although Experiment 3 supports domain specificity, additional nonsocial domains and hybrid contexts would further clarify the boundary conditions of group-related network schemas"
- "Finally, the participant samples in the present studies consisted primarily of undergraduate students. Individuals with substantial work experience may possess different experiences with task groups, and it therefore remains an open question whether typology-driven network learning generalizes to nonstudent populations, such as individuals working in industrial or organizational settings". On the model specifically the authors caution: "Importantly, this does not imply that stronger schemas invariably promote greater abstraction without constraint. Excessive multistep abstraction could, in principle, lead to the inference of nonexistent relationships, thereby impairing memory accuracy. Accordingly, memory performance is not necessary to be linearly related to the level of multistep abstraction"
- and they note that "An important open question concerns how group-related network schemas are formed" and "An important direction for future research is to determine how group-related network schemas are formatted in the mind".

**Future directions (from the paper):**

None recorded.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | general; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params, alpha (HIGH confidence that no value is reported and that alpha is not listed among the free parameters; LOW confidence about what was actually done, since the update equation requires some value for it).
- all_models_tested, n_params (recorded as null: the paper never states the number of free parameters for any of the three models).
- model_comparison_metric and how_model_fit (MEDIUM: the paper describes two distinct procedures, individual maximum-likelihood fits with free gamma and a group-level mixed-effects BIC comparison over fixed gamma, and does not say how they relate. I have reported both separately rather than merging them).
- model_mb_mf (MEDIUM: the successor representation's intermediate status is standard in the literature the paper cites, but the paper itself never classifies the model).
- wc_rule7 (MEDIUM: model comparison on real data was performed, but on a grid-gamma group-level version of the model rather than on the individually fitted winning model).
- social_param (MEDIUM: gamma is not a social parameter by construction; it is the parameter on which the social manipulation acts. Coded that way and explained).

---

Study ID `14cebe83ffb252c25_s4` · [Open this study on the review website](../index.html#paper/zhang2026a)
