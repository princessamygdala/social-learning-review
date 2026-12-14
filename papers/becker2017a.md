# Becker et al. (2017)

**Network dynamics of social influence in the wisdom of crowds**

Becker, J., Brackbill, D., & Centola, D. (2017). Network dynamics of social influence in the wisdom of crowds. *Proceedings of the National Academy of Sciences*, *114*(26), E5070–E5076. https://doi.org/10.1073/pnas.1615978114

2017 · peer-reviewed journal · [DOI: 10.1073/pnas.1615978114](https://doi.org/10.1073/pnas.1615978114)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Tags: online, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** In decentralized networks, exchanging estimates improved both individual and group accuracy because less accurate people revised more and more accurate people held firm; in centralized networks the group's fate depended almost entirely on whether the central individual happened to be right. Social influence is not inherently corrosive to collective judgment, but centralization makes group accuracy hostage to one person.

**Research question (LLM generated):** Whether social influence helps or harms the accuracy of collective estimates, and how this depends on the structure of the communication network.

**Study focus (LLM generated):** Social influence learning / wisdom of crowds — how network structure (centralized vs. decentralized) affects collective estimation accuracy through social influence dynamics.

**Task description:** Participants in groups of 40 were shown image prompts (e.g., a plate of food) and asked to estimate a numerical quantity (e.g., caloric content). In network conditions, they observed the average estimate of their network neighbors and revised their answers over two additional rounds; control participants revised without social information.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Group (network neighbors); average estimate of directly connected peers. |
| Target (learns about) | World; true numerical quantity (caloric content, percentages, counts). |
| f, model | weighted averaging or opinion pooling |
| θ, parameters | alpha_i (self-weight on own estimate; 1 - alpha_i on neighbors' mean) |
| θ, social parameter | alpha_i |
| Y, fit to | choice behavior (numerical estimates / revisions) |

## Computational level

**Players:** Multi-agent (groups of 40), symmetric (decentralized condition) or asymmetric (centralized condition with one highly connected central node); plus independent control groups of 40.

**Agent constellation:** Network (Explicit graph manipulation: centralized vs. decentralized communication networks among groups of 40, where the network topology (who is connected to whom) is the manipulated variable, matching the Network definition directly.)

**Topic (LLM generated):** Norms, conformity and collective influence; Advice, instruction and communicated information; Social transmission and cascades; Collective decision-making; Social cue integration

**Agent goal:**

- Inference: Inferring an unknown numerical world quantity from an image prompt (for example the caloric content of a plate of food, counts, percentages), first independently and then by combining one's own estimate with the average estimate of network neighbors over two revision rounds.

**Partner type:** human (Real other participants forming 40-person networks; each subject saw only the average estimate of their directly connected peers and was given no information about the network structure.)

**Setting:** online

**Stimuli:** Image prompts (e.g., plates of food, photographs of people), numerical estimation questions (count-based and percentage-based).

**Keywords:** social networks, collective intelligence, social learning, wisdom of crowds, experimental social science

### Main results and effect sizes

- Main Results:
- In decentralized networks, average individual error decreased by 23% from round 1 to round 3 (n=13 trials, P<0.001, Wilcoxon signed rank test)
- Median group estimate error decreased by 12% in decentralized networks (round 1: 0.76 SD, round 3: 0.67 SD; n=13, P<0.001)
- Mean group estimate error decreased by 10% in decentralized networks (round 1: 0.69 SD, round 3: 0.62 SD; n=13, P<0.01)
- Correlation between individual error and revision magnitude (rho = 0.41, 95% CI [0.39, 0.43], n=4,340 estimates)
- Partial correlation between accuracy and self-weight controlling for neighborhood distance (rho = 0.25, 95% CI [0.22, 0.28], n=4,340)
- Revision coefficient correlated with improvement in group mean in decentralized networks (rho = -0.71, 95% CI [-0.82, -0.56], n=59)
- In centralized networks, central node's initial estimate strongly predicted group mean change (rho = 0.92, 95% CI [0.88, 0.95], n=57)
- Centralized networks: when central node toward truth, mean error decreased 43%; when away from truth, mean error increased 19%
- Control condition showed only 3% decrease in individual error, no significant change in group mean (P>0.94) or median (P>0.64)

**Effect sizes:**

- Main Results:
- In decentralized networks, average individual error decreased by 23% from round 1 to round 3 (n=13 trials, P<0.001, Wilcoxon signed rank test)
- Median group estimate error decreased by 12% in decentralized networks (round 1: 0.76 SD, round 3: 0.67 SD; n=13, P<0.001)
- Mean group estimate error decreased by 10% in decentralized networks (round 1: 0.69 SD, round 3: 0.62 SD; n=13, P<0.01)
- Correlation between individual error and revision magnitude (rho = 0.41, 95% CI [0.39, 0.43], n=4,340 estimates)
- Partial correlation between accuracy and self-weight controlling for neighborhood distance (rho = 0.25, 95% CI [0.22, 0.28], n=4,340)
- Revision coefficient correlated with improvement in group mean in decentralized networks (rho = -0.71, 95% CI [-0.82, -0.56], n=59)
- In centralized networks, central node's initial estimate strongly predicted group mean change (rho = 0.92, 95% CI [0.88, 0.95], n=57)
- Centralized networks: when central node toward truth, mean error decreased 43%; when away from truth, mean error increased 19%
- Control condition showed only 3% decrease in individual error, no significant change in group mean (P>0.94) or median (P>0.64)

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (network neighbors) [social] |
| Source content | outcomes (average estimates of connected peers) [social] |
| Target type | world [non-social] |
| Target content | state (true numerical quantity, e.g., caloric content, percentage) [non-social] |

## Algorithmic level

**Winning model:** DeGroot model of social learning: R_{t+1, i} = alpha_i * R_{t, i} + (1 - alpha_i) * R_bar_{t, j in N_i}, extended with non-i.i.d. self-weights correlated with accuracy.

**Family:** weighted averaging or opinion pooling

**Family, as the paper names it (from the paper):** DeGroot model (weighted averaging / linear opinion pooling)

**Class:** Belief updating (social influence aggregation)

**MB / MF / Bayesian:** N/A

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- alpha_i: self-weight — weight individual i places on their own estimate relative to social information. Not fitted per se; empirically estimated from revision behavior. Correlated with accuracy (partial rho = 0.25). [S]
- (1 - alpha_i): weight placed on average neighborhood estimate [S]
- Network structure (centralized vs. decentralized): determines social influence weight distribution

**Update rule (LLM generated):**

```text
R_{t+1, i} = α_i × R_{t, i} + (1 − α_i) × R̄_{t, j∈N_i} ['Theoretical Model' section, Results: 'R t+1, i = α i × R t, i + (1−α i) × R̄ t, j∈Ni', where R_{t, i} is the response of subject i at time t, α_i the self-weight, and R̄_{t, j∈N_i} the average estimate of subject i's network neighbors at time t]
```

**Social term (LLM generated):**

```text
(1 − α_i) × R̄_{t, j∈N_i}: the weight placed on the average estimate of network neighbors [same equation, 'Theoretical Model' section]
```

**Social parameter(s):** alpha_i (self-weight) — the degree to which an individual weights their own estimate vs. social information; when correlated with accuracy, it produces accuracy-weighted social influence that improves collective estimates.

**Social parameter, fitted value:** alpha_i = 0.25

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| DeGroot model (i.i.d. self-weight) | DeGroot | 1 | analytical predictions |
| DeGroot model (non-i.i.d. self-weight, accuracy-correlated) | DeGroot | 1 | analytical predictions + empirical correlation |

**Comparison metric:** No formal model comparison metric (BIC/AIC etc.); theoretical predictions tested against experimental data using Wilcoxon signed rank tests and correlation analyses.

**Fitting method:** params-calculated-independently (self-weights inferred from observed revision behavior, not fitted via optimization)

**Fitted data:** choice behavior (numerical estimates / revisions)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | Yes |
| 4. Fit the parameters | No |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (no neuroimaging)

### Peak coordinates (MNI)

N/A (no neuroimaging)

## Study methodology, limitations and future directions

**Study design:** experiment (network structure: decentralized vs centralized vs no-social-influence control)

**Field of study:** Psychology

**Method:** behavioral / online

**Population:** healthy adults

**Sample size:** N=1,360 total (520 in decentralized networks across 13 trials, 520 in centralized networks across 13 trials, 320 in control groups across 8 groups); recruited from Amazon Mechanical Turk (World Wide Web).

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (In decentralized networks the revision coefficient (correlation of individual accuracy with self-weight) predicted improvement in group-mean accuracy; in centralized networks the group estimate was biased toward the central node's self-weight.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Authors acknowledge that previous small-group studies (e.g., Lorenz et al., 2011) found social influence undermines wisdom of crowds, and show this was due to insufficient statistical power with small groups
- effects of social influence on collective accuracy are significantly strengthened with larger population sizes
- centralized networks can bias collective estimates toward beliefs of central individuals
- results depend on the correlation between accuracy and self-weight, which may not hold in all contexts.

**Future directions (from the paper):**

- process interventions may benefit from managing communication networks
- implications for the design of collective decision processes

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_comparison_metric: LOW — no formal model comparison metric used; theoretical predictions tested rather than models fitted and compared
- all_models_tested: MEDIUM — the "models" are variants of the DeGroot framework (i.i.d. vs. non-i.i.d. self-weight) rather than distinct competing models
- how_model_fit: MEDIUM — characterized as "params-calculated-independently" but this is approximate; self-weights are inferred from behavior, not formally estimated
- wc_guidelines rule 3 (simulate): MEDIUM — simulations referenced in SI Appendix but not accessible to verify
- eligibility_flag: MEDIUM — borderline case for "uses computational modeling" criterion given the model is more of an analytical/theoretical framework

---

Study ID `a204653ce20c31792_s1` · [Open this study on the review website](../index.html#paper/becker2017a)
