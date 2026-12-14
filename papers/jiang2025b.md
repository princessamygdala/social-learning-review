# Jiang et al. (2025), Study 2 of 3

**Humans learn to prefer trustworthy AI over human partners**

Jiang, Y., Brinkmann, L., Nussberger, A.-M., Soraperra, I., Bonnefon, J.-F., & Rahwan, I. (2025). Humans learn to prefer trustworthy AI over human partners. *arXiv preprint*, arXiv:2507.10324.

2025 · preprint · [code/repository](https://osf.io/zuyn8/)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Studies in this paper: [Study 1](jiang2025a.md) · Study 2 · [Study 3](jiang2025c.md)

Tags: preregistered, preprint, code available, online, Healthy adults, Behavioral economics / Economics

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** Disclosure had two separable effects: an initial reluctance to engage bots that was not grounded in any expectation that they would return less, and, with experience, better calibrated beliefs and a reversal toward preferring them. Separate beliefs about partner types only formed when identity was labeled, so transparency is what turns undifferentiated learning into learning about kinds of agent.

**Research question (LLM generated):** Whether labeling which partners are artificial allows people to form type-specific beliefs and to learn to prefer the more trustworthy type.

**Study focus (LLM generated):** Whether disclosing partner identity lets selectors form type-specific beliefs and learn to prefer bots: identity transparency manipulated between subjects

**Task description:** In each round a selector endowed with 10 points was paired with two candidates and sent both the same free-text question; each candidate replied independently and both replies were shown to the triad. The selector chose to invest in one candidate or keep the points (invested points were tripled), while candidates simultaneously stated via strategy method how much of 30 points they would return, and selectors reported their expected return from each candidate before decisions were revealed. Groups of 15 (5 selectors, 10 candidates) were re-matched each round. All participants were told some candidates could be bots. In the transparent condition each candidate was labeled human or bot with an icon; the opaque condition replicated Study 1's hybrid setup. Matching was synchronized so everyone played exactly 10 rounds.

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

**Agent constellation:** Group

**Topic (LLM generated):** Social exchange; Mentalizing and social inference; Groups, identity and social structure; Advice, instruction and communicated information; Partner choice; Reciprocity; Trust and trustworthiness; Group attributes and stereotypes; Intergroup impression formation; Source credibility and expertise

**Agent goal:**

- Prediction: Predicting each candidate's return (0-30 points) given their message, reported before decisions were revealed and tracked separately for human and bot candidates under transparency.
- Inference: Inferring the trustworthiness of a human versus a bot candidate type from their replies and disclosed identity, including whether promises will be honoured.
- Action / policy: Choosing each round to invest in Candidate A, invest in Candidate B, or keep the 10 points.

**Partner type:** mixed (All groups hybrid: five human and five GPT-4o bot candidates per group of 15; identity displayed via icons in the transparent condition and hidden in the opaque condition.)

**Setting:** online

**Stimuli:** Text messages (free-form chat), monetary point outcomes, candidate identity labels (in transparent condition)

### Main results and effect sizes

- Main Results:
- Transparency produced an initial bias AGAINST bots: first two rounds P(select bot) = 0.36 +/- 0.03 vs P(select human) = 0.53 +/- 0.04 (d = -0.59, t(14) = -2.30)
- The early bias was not belief-driven: selectors did not expect bots to return less in those rounds (d = -0.48, t(14) = -1.85)
- Preference reversed with experience: second half P(select bot) = 0.54 +/- 0.03 vs P(select human) = 0.39 +/- 0.04 (d = 0.57, t(14) = 2.20)
- Transparency improved belief calibration, reducing underestimation of bot returns relative to opaque
- Cross-validated model comparison: the four-learning-rate model beat the single-belief model ONLY under transparency, indicating type-specific beliefs form only when identity is disclosed
- Human candidates did not compete by raising offers; they lowered returns, keeping payoff stable despite being chosen less. Selection probability correlated with average returns across groups (r = 0.62)

**Effect sizes:**

- Transparency produced an initial bias AGAINST bots: first two rounds P(select bot) = 0.36 +/- 0.03 vs P(select human) = 0.53 +/- 0.04 (d = -0.59, t(14) = -2.30)
- The early bias was not belief-driven: selectors did not expect bots to return less in those rounds (d = -0.48, t(14) = -1.85)
- Preference reversed with experience: second half P(select bot) = 0.54 +/- 0.03 vs P(select human) = 0.39 +/- 0.04 (d = 0.57, t(14) = 2.20)
- Transparency improved belief calibration, reducing underestimation of bot returns relative to opaque
- Cross-validated model comparison: the four-learning-rate model beat the single-belief model ONLY under transparency, indicating type-specific beliefs form only when identity is disclosed
- Human candidates did not compete by raising offers; they lowered returns, keeping payoff stable despite being chosen less. Selection probability correlated with average returns across groups (r = 0.62)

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

**Field of study:** Behavioral economics / Economics

**Method:** online / behavioral

**Population:** healthy adults (18–76)

**Sample size:** N = 300: 150 opaque and 150 transparent (15 hybrid groups per condition, 10 human players per group). Prolific, UK/USA. Opaque 79 female, M_age 36.02 +/- 12.08; transparent 86 female, M_age 35.53 +/- 11.86.

**Publication type:** preprint

**Preregistered:** Yes (https://osf.io/zuyn8/)

**Code / repository:** [https://osf.io/zuyn8/](https://osf.io/zuyn8/)

**Limitations (from the paper):**

- Our study does not aim to offer universal conclusions about partner selection in hybrid societies"
- "it remains possible that future AI models or models guided by carefully tailored, task-specific instructions could become more adept at forming partnerships with humans"
- "perceptions of AI agents are likely to evolve as people gain more experience interacting with them in everyday life"
- absence of individual reputation mechanisms in experimental setting limited human candidates' ability to compete
- results based on specific LLM (GPT-4o) though post-hoc checks with other LLMs showed consistency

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

- model_params fitted values: LOW — exact numerical fitted values for learning rates not reported in available text; only qualitative descriptions (e.g., "near zero, " "nonzero")
- effect_size for model comparison: MEDIUM — out-of-sample log-likelihood values shown in figure (Supplementary Fig. 9d) but exact values not reported in text
- doi: LOW — paper appears to be an arXiv preprint; no DOI explicitly stated in the extracted text
- publication_type: MEDIUM — identified as preprint based on arXiv formatting in header; could be under review

## Task figure

![Task figure](../task_figures/a89991d8ca0b50e35.jpg)

Automatically extracted from the paper PDF: the largest image on the page carrying the Figure 1 caption. Occasionally this is the wrong panel.

---

Study ID `a89991d8ca0b50e35_s2` · [Open this study on the review website](../index.html#paper/jiang2025b)
