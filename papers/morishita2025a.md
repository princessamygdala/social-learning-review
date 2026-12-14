# Morishita et al. (2025)

**Whom do we prefer to learn from in observational reinforcement learning?**

Morishita, G., Murawski, C., Yadav, N., & Suzuki, S. (2025). Whom do we prefer to learn from in observational reinforcement learning? *PLoS Computational Biology*, *21*(12), e1013143. https://doi.org/10.1371/journal.pcbi.1013143

2025 · peer-reviewed journal · [DOI: 10.1371/journal.pcbi.1013143](https://doi.org/10.1371/journal.pcbi.1013143)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 2

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), preregistered, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** People preferred consistent, high-performing partners, and those with the strongest such preference relied more on copying the partner's action than on extracting reward information from what the partner obtained. Model choice and learning style are coupled, so who is selected as a source partly determines what is learned from them.

**Research question (LLM generated):** Whom people choose to observe when they are free to select which partner to learn from.

**Study focus (LLM generated):** Observational learning -- partner selection preferences based on decision noise level and relationship to imitative vs. reward-based learning styles

**Task description:** Participants first passively observed two simulated partners (high-noise and low-noise) performing a three-armed bandit task, then selected one partner for an observational learning phase in which they observed the partner's choices and outcomes before making their own choice (without seeing their own outcome).

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (selected partner); partner's actions and reward outcomes in a three-armed bandit task |
| Target (learns about) | World; option reward probabilities / action values for the three-armed bandit options |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α_V, α_A, w_A, β |
| θ, social parameter | \$w_A\$ |
| Y, fit to | choice behavior |

## Computational level

**Players:** Single agent (participant), dyadic (one selected simulated partner per block; 2 potential partners observed per block)

**Agent constellation:** Dyadic-observation [medium confidence] (Participants sequentially (not simultaneously) passively observe two potential partners (high-noise, low-noise) one at a time in separate blocks, then select one partner for a further observational-learning phase with that single partner; at any given time only one partner is being observed, so coded Dyadic-observation rather than Group.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Mentalizing and social inference; Copy strategies; Observational learning; Imitation; Competence and reliability as attributes

**Agent goal:**

- Prediction: Predicting the reward probabilities (0.25/0.50/0.75) of three fractal options entirely from the partner's observed choices and outcomes, since the participant's own outcome was never shown.
- Evaluation: Evaluating which of two observed partners is the more valuable source to learn from, on the basis of their observed performance, predictability and information gain during the Passive Observation task.
- Action / policy: Choosing a partner in the Partner Selection task, and choosing among the three bandit options in the Observational Learning task under a weighted mixture of action-learning (imitation) and reward-learning systems.

**Partner type:** artificial (Partners were simulated Q-learning agents (learning rate 0.3; inverse temperature 20.0 for the low-noise partner, 1.5 for the high-noise partner) presented with real human face images and described as previous human participants; participants were debriefed about the deception and none reported strong doubt.)

**Setting:** lab

**Stimuli:** Abstract fractals, binary reward feedback (rewarded/not rewarded), human face images (to distinguish partners)

### Main results and effect sizes

- Most participants preferred the low-noise (high-performing) partner over the high-noise partner (b = -1.06 +/- 0.25, t(55) = -4.27, p < 0.001)
- Partner performance was the strongest predictor of partner selection (b = 0.759 +/- 0.169), followed by predictability (b = 0.389 +/- 0.161); information gain had no reliable effect (b = -0.142 +/- 0.193)
- Participants who preferred low-noise partners showed greater reliance on imitation (action learning weight; Cohen's d = 0.58)
- Partner's past action positively influenced participant choices (b = 0.83 +/- 0.06); partner's past reward also influenced choices (b = 1.63 +/- 0.11)
- The effect of partner's action was negatively modulated by preference for high-noise partner (interaction b = -1.69 +/- 0.15)
- Within-participant: imitation was suppressed when partner was high-noise (action x noise interaction b = -0.375 +/- 0.021)

**Effect sizes:**

- Partner noise effect on selection: b = -1.06 +/- 0.25 (logistic regression coefficient)
- Performance as predictor of selection: b = 0.759 +/- 0.169 (standardized)
- Predictability as predictor: b = 0.389 +/- 0.161 (standardized)
- Partner action main effect on behavior: b = 0.83 +/- 0.06
- Partner reward main effect on behavior: b = 1.63 +/- 0.11
- Action x partner selection interaction: b = -1.69 +/- 0.15
- Difference in action learning weight by partner preference: Cohen's d = 0.58
- Within-participant action x noise interaction: b = -0.375 +/- 0.021

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (selected partner) [social] |
| Source content | action/policy + outcome [social] |
| Target type | world (option reward probabilities) [non-social] |
| Target content | stimulus (option values / reward probabilities) [non-social] |

## Algorithmic level

**Winning model:** Full model: weighted combination of Action Learning (imitation) and Reward Learning (observational RL), with parameters $\alpha_A$, $\alpha_V$, \$w_A\$, $\beta$

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** EWA

**Class:** Prediction error learning (dual-system: imitation + observational reward learning)

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- $\alpha_V$ (learning rate for reward learning, observational value update): constrained [0,1]; mean fitted value not reported in main text
- $\alpha_A$ (learning rate for action imitation): constrained [0,1]; mean fitted value not reported in main text
- \$w_A\$ [S] (weight of action learning / imitation vs. reward learning): constrained [0,1]; key social parameter -- higher values indicate greater reliance on imitating the partner's actions; mean fitted value not reported numerically but posterior densities shown in S5 Fig
- $\beta$ (inverse temperature): $\geq$ 0; mean fitted value not reported in main text

**Update rule (LLM generated):**

$$
V_{X,t} \leftarrow  V_{X,t-1} + \alpha _V (R_t - V_{X,t-1})
$$

**Social term (LLM generated):**

$$
A_{chosen,t} \leftarrow  A_{chosen,t-1} + \alpha _A (1 - A_{chosen,t-1})
$$

**Social parameter(s):** \$w_A\$ -- the weight parameter determining the relative reliance on learning from the partner's actions (imitation) versus the partner's reward outcomes. Higher \$w_A\$ indicates greater imitation tendency. This was the key parameter distinguishing participants who preferred low-noise vs. high-noise partners (Cohen's d = 0.58).

**Social parameter, fitted value:** \$w_A\$ = 0.58 (range 0–1)

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Full model | Weighted Action Learning + Reward Learning (Q-learning) | 4 | WAIC |
| Action Learning model | Action imitation only | 2 | WAIC |
| Reward Learning model | Q-learning (observational) | 2 | WAIC |
| Dynamic-weight model | Weighted Action + Reward with time-varying weight | not specified (>4) | WAIC |

**Comparison metric:** WAIC (Widely-applicable Akaike Information Criterion)

**Fitting method:** individual-level-fit (Bayesian hierarchical modeling using MCMC in Stan; 4 chains, 1000 warmup + 1000 sampling iterations)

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

**Study design:** experiment (decision-noise level of the observed partner (high-noise vs low-noise simulated agents), with participant-chosen partner selection)

**Field of study:** Psychology

**Method:** behavioral

**Population:** undergraduates (18–28)

**Sample size:** Pilot: N = 20 (15 females, 4 males, 1 unidentified; age range 18-28, mean 22.5 +/- 2.86); Main: N = 55 (35 females, 20 males; age range 18-29, mean 22.98 +/- 3.25). Combined for exploratory analyses: N = 74 (after excluding 1 pilot participant). All university student sample.

**Publication type:** peer-reviewed journal

**Preregistered:** Yes (OSF: https://osf.io/g6etf; main experiment only -- exploratory analyses were not preregistered)

**Role of modeling:** mediator / correlate (The imitation (action-learning) weight was higher in participants who preferred low-noise partners than in those who preferred high-noise partners, and within participants imitation increased when the observed partner was low-noise, so the learning-style parameter tracked both partner preference and the noise manipulation.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Decision noise and performance were inherently linked, making it difficult to determine whether participants' preferences were driven by the partner's exploration style or by their observed success
- the task structure may not have strongly incentivized exploration, potentially reducing motivation to select the high-noise partner
- the within-participant analysis included only a subset of participants who selected both high- and low-noise partners at least once, raising the possibility of selection bias
- cognitive load of tracking a high-noise partner was not measured
- social and psychological traits (e.g., trustworthiness, ideological alignment) that may impact partner preference were not examined
- the one-time partner selection design did not capture how preferences evolve through repeated interactions

**Future directions (from the paper):**

- Future research could further investigate this possibility by modifying the task to increase the necessity of exploration. For instance, associations between choices and reward probabilities could be swapped midway through the task, or the reward probabilities systematically altered over time.
- To better tease apart these influences, future studies should experimentally decouple exploration from performance and predictability.
- More broadly, potential influences like cognitive load highlight the need for future work to account for a wider range of factors in partner selection.
- To address this issue more directly, future work should systematically manipulate partner noise levels within participants.
- Investigating how attributes such as trustworthiness or political alignment affect partner preference in observational learning could yield critical insights into the mechanisms of social learning and decision-making.
- Another promising direction for future research involves investigating how preferences for learning partners evolve over time through repeated interactions.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: none; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM confidence -- exact mean fitted values not reported numerically in main text; posterior densities shown in supplementary figures (S5 Fig) which are TIFF images not accessible
- all_models_tested (dynamic-weight model n_params): LOW confidence -- number of parameters for the dynamic-weight model not specified in the main text; described in S1 Text (DOCX supplement not accessible)

## Task figure

![Task figure](../task_figures/af7418c99b2e431f9.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `af7418c99b2e431f9_s1` · [Open this study on the review website](../index.html#paper/morishita2025a)
