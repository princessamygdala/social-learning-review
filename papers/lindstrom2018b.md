# Lindström & Tobler (2018), Study 1 of 4

**Incidental ostracism emerges from simple learning mechanisms**

Lindström, B., & Tobler, P. N. (2018). Incidental ostracism emerges from simple learning mechanisms. *Nature Human Behaviour*, *2*(6), 405–414. https://doi.org/10.1038/s41562-018-0355-y

2018 · peer-reviewed journal · [DOI: 10.1038/s41562-018-0355-y](https://doi.org/10.1038/s41562-018-0355-y)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 5

Studies in this paper: Study 1 · [Study 2](lindstrom2018c.md) · [Study 3](lindstrom2018d.md) · [Study 4](lindstrom2018e.md)

Tags: behavioral, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** When people repeatedly chose whom to interact with, some group members ended up rarely chosen, and who they were was determined largely by chance early interactions rather than by whether they had exploited anyone. Exclusion emerges as a side effect of learning which partners have paid off so far, since an unlucky start reduces subsequent opportunities and thereby locks itself in.

**Research question (LLM generated):** Whether social exclusion can arise from ordinary reward learning about partners rather than from any judgment about who deserves to be excluded.

**Study focus (LLM generated):** Cooperation learning and incidental ostracism: how reinforcement-learning-driven partner choice in a repeated Prisoner's Dilemma produces path-dependent exclusion of group members

**Task description:** Anonymous groups of six played 35 periods of an iterated Prisoner's Dilemma with free partner choice: in each period every player selected one partner and an action, and interactions were realized both as initiator and as responder. Payoff accounting (cumulative vs one randomly selected interaction per period) and whether each player's previous-period popularity was displayed were crossed as between-subjects conditions.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Self; own payoff outcomes from social interactions (monetary rewards from PD/coordination game). Source: self. |
| Target (learns about) | Other (specific partners); expected value of interacting with each partner, driving partner selection. Target: other. |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | α (learning rate), β (softmax temperature), C (initial value of cooperation) |
| θ, social parameter | ω |
| Y, fit to | choice behavior (partner selection choices, trial-by-trial) |

## Computational level

**Players:** Multi-agent (6-person groups), asymmetric roles (initiator/responder per period); dynamic partner selection.

**Agent constellation:** Network (Paper explicitly frames the task and analysis around 'dynamic social networks': in 6-person groups, participants choose a partner each period (and can be chosen by up to 5 others), producing an evolving partner-choice graph whose structure (in-degree/popularity, path dependence) is directly analyzed; this goes beyond simple simultaneous group exposure to an explicit network/graph structure.)

**Topic (LLM generated):** Social exchange; Modulators and contexts of learning; Groups, identity and social structure; Partner choice; Reciprocity; Social exclusion and isolation; Social networks

**Agent goal:**

- Prediction: Predicting the payoff from interacting with each of the five possible partners, formalized as Rescorla-Wagner value updating over partners and over actions using payoff prediction errors.
- Evaluation: Valuing each group member as an interaction partner, the learned quantity whose distribution across the group constitutes popularity and, inversely, objective ostracism.
- Action / policy: Selecting one partner per period and choosing Cooperate or Defect as initiator and as responder.

**Partner type:** human (Real, anonymous co-participants in groups of six, interacting in real time; the paper states explicitly that no deception was used.)

**Setting:** lab

**Stimuli:** Abstract numbered player identifiers (Player 1–6), binary action choices (A/B), monetary payoff matrix outcomes.

### Main results and effect sizes

- Experiment 1 (n = 186 anonymous participants in six-person groups) had players repeatedly select both a partner and an action in iterated Prisoner's Dilemma games on a dynamic social network of fixed size, over 35 free-choice periods
- Objective ostracism, defined as the shortfall between a player's actual in-degree and the in-degree expected if everyone were chosen once per round, was substantial: the Gini coefficient was about .32 (bootstrapped 95% CI [.29, .36]), matching the .32 to .39 range found in four pre-existing real-world friendship networks, and far exceeded what random partner selection would produce (Gini about .087; K-S D = 0.34)
- The measure had construct validity, with higher objective ostracism predicting stronger subjective ostracism on the need-threat scale (Cronbach's alpha = 0.91), and this held controlling for total payoff and for each subscale separately
- The decisive contrast between accounts was won by path dependence rather than free-riding: early objective ostracism in the first five periods strongly predicted ostracism in the final five periods when controlling for free-riding (beta = 1.2, SE = 0.24, t = 5.1), while early free-riding predicted final ostracism neither as initiator nor responder (smallest p = .09)
- Restricting to the 64 participants who never defected as initiator gave an even stronger path-dependent relationship (beta = 1.79, SE = 0.44, t = 3.9) that still predicted subjective ostracism (beta = 0.28, SE = 0.08, t = 3.58), so players of objectively equivalent or better quality became and stayed ostracized
- A generative agent-based model in which each agent learns partner and action values by Rescorla-Wagner updating, with no instrumental motivation to punish, beat a formalization of the instrumental account with the same number of free parameters: 168 of 186 participants were better explained by the emergence model (164 at delta BIC > 10) against four favoring the instrumental model, with an exceedance probability of 1
- Model validation went beyond fit: simulating the emergence model at the median estimated parameters reproduced path-dependent ostracism, and the instrumental model at its own empirical parameters did not

**Effect sizes:**

- Gini about .087; K-S D = 0.34; Cronbach's alpha = 0.91; beta = 1.2, SE = 0.24, t = 5.1; beta = 1.79, SE = 0.44, t = 3.9; beta = 0.28, SE = 0.08, t = 3.58; 164 at delta BIC > 10

### Source and target

| Role | Coded value |
|---|---|
| Source type | self [non-social] |
| Source content | outcome (monetary payoffs from Prisoner's Dilemma or coordination game interactions) [non-social] |
| Target type | other (specific interaction partners in a 6-person group) [social] |
| Target content | action/policy (which partner to select for future interactions; value of each partner) [social] |

## Algorithmic level

**Winning model:** Rescorla-Wagner 'emergence' RL agent model with 3 free parameters (alpha learning rate, beta softmax inverse temperature, omega weighting of initiator vs responder experience), fitted to individual trial-by-trial choice data; it beat the instrumental (free-riding-avoidance) account for 168/186 participants at delta-BIC > 2 and 164/186 at delta-BIC > 10, with only 4 participants favoring the instrumental model (identical conclusions with AIC).

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- α: learning rate (updates expected value of partner based on prediction error) — mean fitted value not reported in main text (see Supplementary Table 9 for relationship to ostracism)
- β: softmax inverse temperature (controls exploration vs. exploitation in partner choice)
- ω: weighting parameter for initiator vs. responder payoffs [S] (balances how much the agent values outcomes from interactions they initiated vs. responded to)  Note: All three parameters are fitted at the individual level. Exact mean fitted values are referenced in supplementary materials (Supplementary Table 9) which are not accessible in this text. The model uses standard Rescorla-Wagner update rule: V(partner) ← V(partner) + α × (outcome − V(partner)), with softmax action selection over partners.

**Update rule (LLM generated):**

$$
Q_i(t+1) = Q_i(t) + \alpha (R(t) - Q_i(t))
$$

**Social term (LLM generated):**

```text
Values are indexed by partner: 'The predicted value associated with each PD action was represented as a vector of agent/action pairs of length k (k = [n−1]^2): (Q_Cooperate_j, Q_Defect_j, …, Q_Cooperate_{n−1}, Q_Defect_{n−1}) … the agents learned about the value of cooperating or defecting with each potential partner independently' (Supplementary Methods p. 6); R(t) = own game payoff from the interaction as initiator or responder. The rejected social RL variant adds a social weight: P_i = e^{[(1−ω)Q_i + ωS_i]/β} / Σ_j e^{[(1−ω)Q_j + ωS_j]/β}, S_i = proportion of players that selected player i in the preceding period (Supplementary Note 2, Eq. [4], p. 29)
```

**Social parameter(s):** ω — weighting of initiator vs. responder payoff outcomes [S]; this parameter captures how much the agent weights outcomes from self-initiated interactions vs. interactions initiated by others (a social structural parameter governing the social learning dynamics).

**Social parameter, fitted value:** ω

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| Emergence model (RL) | Rescorla-Wagner | 3 | BIC/AIC |
| Instrumental model | Probabilistic grim/heuristic strategy | 3 | BIC/AIC |

**Comparison metric:** BIC (also AIC, with identical results); exceedance probability from random-effects Bayesian model selection.

**Fitting method:** individual-level-fit (models fitted to individual-level trial-by-trial choice data); then simulate-and-compare for generative validation.

**Fitted data:** choice behavior (partner selection choices, trial-by-trial)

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
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | Partial |

## Implementation level

**fMRI model type:** none

**Analysis type:** N/A

**Key regions:** N/A (behavioral study only)

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (game type (Prisoner's Dilemma vs coordination) and imposed initial partner pairing to set path dependence (Experiments 3-4))

**Field of study:** Behavioral economics / Economics

**Method:** behavioral

**Population:** healthy adults

**Sample size:** n = 186 (of N = 456 total across the four experiments; 259 female overall, mean age ~24); cumulative payoff condition n = 78 vs randomized payoff condition n = 108, crossed with popularity visible n = 96 vs not visible n = 90. Run at the Laboratory for Behavioral Economics, University of Zurich.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** characterization (The RL emergence model (fit to Exp1) outperformed the instrumental model and, with fixed parameters, predicted that imposing path dependence via pairing would reduce ostracism, confirmed in Experiments 3-4.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Our experimental model, which was stylized and based on economic games with monetary payoffs, does not directly speak to forms of instrumental ostracism targeted at individuals who are not free-riders in a standard sense"
- "evaluating the emergence models in other experimental situations, involving non-monetary payoffs, represents an important future direction"
- "Other forms of punitive ostracism, such as the silent treatment between spouses, fall outside our emergence account"
- "as our experiments were based on dyadic interactions, where the participants had no knowledge about the payoffs of group members they did not interact with, our findings do not speak to the role of welfare or group-level payoff concerns"
- "it is likely that additional factors contribute to ostracism in real-world social situations (e.g., prior information about other individuals, physical appearance)

**Future directions (from the paper):**

- Evaluating the emergence models in other experimental situations, involving non-monetary payoffs, represents an important future direction.
- Our findings do not speak to the role of welfare or group-level payoff concerns for the emergence of incidental ostracism. This intriguing question could for example be addressed by combining dyadic interaction with group interactions (e.g., in a Public goods game).
- An intriguing possibility for real-world ostracism is the interaction between incidental and instrumental ostracism, so that incidental outcasts become stigmatized.
- It is likely that additional factors contribute to ostracism in real-world social situations (e.g., prior information about other individuals, physical appearance). We view our experimental and computational model as a baseline to which such additional factors can be added.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: social; context: social |
| Algorithmic | parametric; source+target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params: MEDIUM — exact formulas and mean fitted values are in Supplementary Methods/Tables, not accessible in this text file
- social_param (ω): MEDIUM — described conceptually in main text but formula details in supplement
- wc_guidelines rules 5 & 6: MEDIUM — may be in supplement but cannot verify
- effect_size: HIGH — all reported directly in text
- learning_mode: HIGH — clearly described

---

Study ID `a8269fcbdd859d7b8_s1` · [Open this study on the review website](../index.html#paper/lindstrom2018b)
