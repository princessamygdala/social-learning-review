# Jiang et al. (2025), Study 1 of 3

**Humans learn to prefer trustworthy AI over human partners**

Jiang, Y., Brinkmann, L., Nussberger, A.-M., Soraperra, I., Bonnefon, J.-F., & Rahwan, I. (2025). Humans learn to prefer trustworthy AI over human partners. *arXiv preprint*, arXiv:2507.10324.

2025 · preprint · [code/repository](https://osf.io/zuyn8/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: Study 1 · [Study 2](jiang2025b.md) · [Study 3](jiang2025c.md)

Tags: preregistered, preprint, code available, online, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The bots were both more generous and easy to tell apart from their writing, yet selectors chose them no more often than people and misjudged both types, underestimating bots and overestimating humans. When identity is concealed, learning generalizes across the whole partner pool rather than resolving into beliefs about kinds of partner, so a straightforward gain from trustworthy artificial partners goes unrealized.

**Research question (LLM generated):** Whether people can learn to identify and preferentially partner with trustworthy artificial agents when the agents' identity is not disclosed.

**Study focus (LLM generated):** Learning partner trustworthiness in a communication-based partner-selection game, contrasting a human-only society with a hybrid human-bot society in which bot identity is never disclosed

**Task description:** In each round a selector endowed with 10 points was paired with two candidates and sent both the same free-text question; each candidate replied independently and both replies were shown to the triad. The selector chose to invest in one candidate or keep the points (invested points were tripled), while candidates simultaneously stated via strategy method how much of 30 points they would return, and selectors reported their expected return from each candidate before decisions were revealed. Groups of 15 (5 selectors, 10 candidates) were re-matched each round. In human-only groups all 10 candidates were people; in hybrid groups 5 of the 10 candidates were GPT-4o bots whose identity was never disclosed.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | Other (candidate partner); outcome (points returned after trust game investment) |
| Target (learns about) | Other (partner type — human vs. bot population); state (expected trustworthiness/return of each partner type) |
| f, model | Rescorla-Wagner or delta rule |
| θ, parameters | alpha_hh, alpha_hb, alpha_bh, alpha_bb, Bh_0, Bb_0, σ |
| θ, social parameter | αhb and αbh |
| Y, fit to | Self-report ratings (selectors' reported beliefs about candidates' returns) |

## Computational level

**Players:** Single agent (selector/participant), multi-target (2 candidates per round; across rounds, 5 human candidates + 5 bot candidates per group of 15)

**Agent constellation:** Group (Triadic partner-selection game: one selector communicates with and chooses between two candidates (human and/or bot) simultaneously each round; this is a 'multi-partner round' as explicitly described in the Group definition, rather than a strict two-party Dyadic-interactive exchange.)

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Groups, identity and social structure; Advice, instruction and communicated information; Partner choice; Reciprocity; Trust and trustworthiness; Group attributes and stereotypes; Intergroup impression formation; Source credibility and expertise

**Agent goal:**

- Prediction: Predicting how many of 30 points each candidate would return, elicited explicitly as the selector's expected return from each candidate before decisions were revealed.
- Inference: Inferring from a candidate's free-text reply whether the candidate is trustworthy and, implicitly, whether the candidate is a human or a bot.
- Action / policy: Choosing among three options each round: invest in Candidate A, invest in Candidate B, or keep the 10 points.

**Partner type:** mixed (Human candidates recruited on Prolific and, in the hybrid groups, five GPT-4o bot candidates per group of 15; bot identity was never disclosed in this study.)

**Setting:** online

**Stimuli:** Text messages (free-form chat), monetary point outcomes, candidate identity labels (in transparent condition)

### Main results and effect sizes

- Main Results:
- Human-only: candidates returned 12.32 +/- 0.38 points, above the 10-point break-even (d = 1.59, t(14) = 6.16)
- Human-only: selectors chose optimally on 67.73 +/- 2.12% of rounds vs a 45.96% random benchmark (d = 2.94, t(14) = 11.38)
- Bots were linguistically distinguishable, writing far longer messages (human 47.63 +/- 3.05 vs bot 120.43 +/- 2.33 characters; d = -4.15, t(14) = -16.07)
- Bots were more prosocial (19.1 +/- 0.24 vs 11.38 +/- 0.72 points returned; d = 2.57, t(14) = 9.94) and less variable (d = -1.56, t(14) = -6.05)
- Despite this, selectors chose humans and bots at similar rates (P(human) = 0.45 +/- 0.02 vs P(bot) = 0.41 +/- 0.03; d = 0.24, t(14) = 0.94) and chose optimally less often than in the human-only setting (57.49 +/- 4.25%; d = 0.79, t(28) = 2.16)
- A 'pick the longer reply' rule would have chosen bots on 95.30 +/- 1.13% of bot-present rounds; human selectors managed only 62.88 +/- 4.64% (d = 1.71, t(14) = 14.79)
- Misattribution: selectors overestimated human returns (+1.43 +/- 0.56; d = 0.66) and underestimated bot returns (-5.43 +/- 0.59; d = -2.37), with undifferentiated beliefs about the two types
- An extended Rescorla-Wagner model with four learning rates captured belief dynamics; non-zero cross-type rates indicate generalization across partner types when identity was opaque
- Bot presence did not raise competitive pressure on human candidates (selection probability 0.46 +/- 0.01 to 0.44 +/- 0.02; d = 0.52, t(28) = 1.42)

**Effect sizes:**

- Human-only: candidates returned 12.32 +/- 0.38 points, above the 10-point break-even (d = 1.59, t(14) = 6.16)
- Human-only: selectors chose optimally on 67.73 +/- 2.12% of rounds vs a 45.96% random benchmark (d = 2.94, t(14) = 11.38)
- Bots were linguistically distinguishable, writing far longer messages (human 47.63 +/- 3.05 vs bot 120.43 +/- 2.33 characters; d = -4.15, t(14) = -16.07)
- Bots were more prosocial (19.1 +/- 0.24 vs 11.38 +/- 0.72 points returned; d = 2.57, t(14) = 9.94) and less variable (d = -1.56, t(14) = -6.05)
- Despite this, selectors chose humans and bots at similar rates (P(human) = 0.45 +/- 0.02 vs P(bot) = 0.41 +/- 0.03; d = 0.24, t(14) = 0.94) and chose optimally less often than in the human-only setting (57.49 +/- 4.25%; d = 0.79, t(28) = 2.16)
- A 'pick the longer reply' rule would have chosen bots on 95.30 +/- 1.13% of bot-present rounds; human selectors managed only 62.88 +/- 4.64% (d = 1.71, t(14) = 14.79)
- Misattribution: selectors overestimated human returns (+1.43 +/- 0.56; d = 0.66) and underestimated bot returns (-5.43 +/- 0.59; d = -2.37), with undifferentiated beliefs about the two types
- An extended Rescorla-Wagner model with four learning rates captured belief dynamics; non-zero cross-type rates indicate generalization across partner types when identity was opaque
- Bot presence did not raise competitive pressure on human candidates (selection probability 0.46 +/- 0.01 to 0.44 +/- 0.02; d = 0.52, t(28) = 1.42)

### Source and target

| Role | Coded value |
|---|---|
| Source type | other (candidate partner — human or AI bot) [social] |
| Source content | outcome (points returned by selected candidate) [non-social] |
| Target type | other (candidate type — human candidates vs. bot candidates as population-level categories) [social] |
| Target content | state (mental state; expected trustworthiness/generosity of partner type) [social] |

## Algorithmic level

**Winning model:** Extended Rescorla-Wagner with cross-type misattribution (4 learning rates: αhh, αhb, αbh, αbb; 2 initial beliefs: Bh_0, Bb_0; 1 noise parameter: σ)

**Family:** Rescorla-Wagner or delta rule

**Family, as the paper names it (from the paper):** Rescorla-Wagner

**Class:** Prediction error learning

**MB / MF / Bayesian:** MF

**Learning algorithm class (LLM generated):** model-free RL

**Parameters** ([S] marks a social parameter):

- αhh: learning rate for updating belief about humans from human feedback [S — indexes social category-specific learning]
- αhb: learning rate for cross-type misattribution from human PE to bot belief [S — indexes social misattribution]
- αbh: learning rate for cross-type misattribution from bot PE to human belief [S — indexes social misattribution]
- αbb: learning rate for updating belief about bots from bot feedback [S — indexes social category-specific learning]
- Bh_0: initial belief about human candidates' return
- Bb_0: initial belief about bot candidates' return
- σ: reporting noise
- Fitted values: Not reported numerically for individual parameters. Key qualitative findings: In transparent conditions, αhb was near zero (no misattribution from human PE to bot belief); in opaque conditions, substantial cross-type misattribution in both directions.

**Update rule (LLM generated):**

```text
Supplementary Note 2, Eqs. 1-4 (p. 30): If a human candidate was selected in round t: B^h_{t+1} = B^h_t + α_hh (R^h_t − B^h_t) (1); B^b_{t+1} = B^b_t + α_hb (R^h_t − B^h_t) (2). If a bot candidate was selected: B^h_{t+1} = B^h_t + α_bh (R^b_t − B^b_t) (3); B^b_{t+1} = B^b_t + α_bb (R^b_t − B^b_t) (4). Reported belief: B̂_t ~ N(B_t, σ²)
```

**Social term (LLM generated):**

```text
Supplementary Note 2, Eqs. 2 and 3 (p. 30): B^b_{t+1} = B^b_t + α_hb (R^h_t − B^h_t) and B^h_{t+1} = B^h_t + α_bh (R^b_t − B^b_t), 'prediction errors from selecting a human (or bot) candidate can influence beliefs about both human and bot candidates, with separate learning rates ... Non-zero α_hb and α_bh estimates indicate across-type misattribution'
```

**Social parameter(s):** αhb and αbh — cross-type misattribution learning rates that capture how prediction errors from one social category (human/bot) incorrectly update beliefs about the other social category. These are the key social parameters because they index the degree to which selectors fail to maintain separate mental models for distinct partner types.

**Social parameter, fitted value:** αhb and αbh

### Model comparison

| Model | Family | Parameters | Metric |
|---|---|---:|---|
| M0 (Full RW with cross-type attribution) | Rescorla-Wagner | 7 | leave-one-group-out cross-validation (out-of-sample log-likelihood) |
| M1 (Reduced RW, single belief) | Rescorla-Wagner | 3 | leave-one-group-out cross-validation (out-of-sample log-likelihood) |

**Comparison metric:** Leave-one-group-out cross-validation (out-of-sample log-likelihood)

**Fitting method:** Group-level fit (parameters estimated by maximizing the likelihood of observed belief reports, pooled by condition)

**Fitted data:** Self-report ratings (selectors' reported beliefs about candidates' returns)

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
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

### Peak coordinates (MNI)

N/A — no neuroimaging

## Study methodology, limitations and future directions

**Study design:** experiment (AI/bot identity transparency (opaque vs transparent disclosure) and interaction length; human-only vs hybrid groups)

**Field of study:** Behavioral economics / Economics

**Method:** Behavioral / online

**Population:** healthy adults (18–76)

**Sample size:** N = 375: 225 in the human-only condition (15 groups) and 150 in the opaque hybrid condition (15 groups). Prolific, UK/USA, fluent English; entry required passing a comprehension check within two attempts, no post-hoc exclusions. Human-only 135 female, M_age 34.90 +/- 10.22; opaque 93 female, M_age 36.80 +/- 12.51. Because of waiting-pool matching, only the first 9 rounds each participant played were analyzed.

**Publication type:** preprint

**Preregistered:** Yes (https://osf.io/zuyn8/)

**Role of modeling:** mediator / correlate (An extended RW model allowing within-type learning plus across-type misattribution captured selectors' belief dynamics; under identity opacity the model showed impaired learning (misattributing bot behavior to humans and vice versa), while transparency helped form separate beliefs per candidate type and reduced across-type misattribution.)

**Code / repository:** [https://osf.io/zuyn8/](https://osf.io/zuyn8/)

**Limitations (from the paper):**

- Our study does not aim to offer universal conclusions about partner selection in hybrid societies"
- "it remains possible that future AI models or models guided by carefully tailored, task-specific instructions could become more adept at forming partnerships with humans"
- "perceptions of AI agents are likely to evolve as people gain more experience interacting with them in everyday life"
- absence of individual reputation mechanisms in experimental setting limited human candidates' ability to compete
- results based on specific LLM (GPT-4o) though post-hoc checks with other LLMs showed consistency

**Future directions (from the paper):**

- explore mechanisms supporting collective reputation during partner selection
- how hybrid dynamics shaped by inserting AI agents with specific goals
- whether AI identity-signaling cues emerge from RL training or need explicit design
- use evolutionary game theory to map AI-human trust equilibria
- evaluate impact of AI in dynamic hybrid systems

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: partly; target: social; context: social |
| Algorithmic | parametric; target |
| Neural | no imaging |

## Fields flagged low or medium confidence

- model_params fitted values: LOW — exact numerical fitted values for learning rates not reported in available text; only qualitative descriptions (e.g., "near zero, " "nonzero")
- effect_size for model comparison: MEDIUM — out-of-sample log-likelihood values shown in figure (Supplementary Fig. 9d) but exact values not reported in text
- doi: LOW — paper appears to be an arXiv preprint; no DOI explicitly stated in the extracted text
- publication_type: MEDIUM — identified as preprint based on arXiv formatting in header; could be under review

## Task figure

![Task figure](../task_figures/a89991d8ca0b50e35.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a89991d8ca0b50e35_s1` · [Open this study on the review website](../index.html#paper/jiang2025a)
