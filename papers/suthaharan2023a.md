# Suthaharan & Corlett (2023)

**Assumed shared belief about conspiracy theories in social networks protects paranoid individuals against distress**

Suthaharan, P., & Corlett, P. R. (2023). Assumed shared belief about conspiracy theories in social networks protects paranoid individuals against distress. *Scientific Reports*, *13*, 6084. https://doi.org/10.1038/s41598-023-33305-w

2023 · peer-reviewed journal · [DOI: 10.1038/s41598-023-33305-w](https://doi.org/10.1038/s41598-023-33305-w)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: none

Tags: Wilson–Collins validated (simulation, parameter and model recovery, posterior predictive checks), online, Clinical or lesion, Psychiatry / Computational psychiatry

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The elevated expectation of instability associated with paranoia appeared in a task with no social content, indicating the belief disturbance is not confined to social situations. Assumed agreement within a person's network was associated with lower distress, so the social environment appears to modulate the consequences of these beliefs rather than their form.

**Research question (LLM generated):** Whether paranoia is accompanied by an expectation that the environment changes unpredictably, and whether believing that one's social contacts share one's conspiracy beliefs is associated with less distress.

**Study focus (LLM generated):** Probabilistic reversal learning and prior beliefs about volatility (HGF) in relation to paranoia and conspiracy endorsement; social element is avatar framing plus self-reported social-network assumed shared belief

**Task description:** Participants chose between three card decks (non-social version) or three avatars (social version) in a probabilistic reversal learning task, learning which option was most rewarding while contingencies shifted. Separately, participants completed self-report measures of paranoia and conspiracy beliefs, and a social network survey about their alters' beliefs.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| X, input (learns from) | World; reward outcome on chosen deck/avatar |
| Target (learns about) | World; reward contingency structure and environmental volatility |
| f, model | hierarchical Gaussian filter |
| θ, parameters | not enumerated in paper (3-level HGF multi-arm bandit perceptual model with softmax-mu03 response model; key parameter mu3^0, initial prior on volatility) |
| Y, fit to | Choice behavior |

## Computational level

**Players:** Single agent (participant), no interactive partners

**Agent constellation:** Individual [medium confidence] (The core reversal-learning task itself (card decks or avatars) is non-interactive/individual (no live responding partner, and the paper explicitly finds no behavioral difference between social-avatar and non-social-deck framings). However, the paper's central analysis explicitly models participants' self-reported real-world social network structure (size, ties, density, centralization) and its interaction with task-derived belief-updating parameters, so Network was chosen as the best fit for the overall study given who-is-connected-to-whom is integral to the model; Individual would also be defensible for the task alone.)

**Topic (LLM generated):** Modulators and contexts of learning; Groups, identity and social structure; Uncertainty and change; Uncertainty and change; Social networks [medium confidence]

**Agent goal:**

- Prediction: Predicting which of three decks (or avatar partners) is currently most likely to be rewarding, under contingencies that shift from 90-50-10 to 80-40-20.
- Action / policy: Choosing which deck/avatar to select and whether to stay or switch after wins and losses (win-switch and lose-stay rates).

**Partner type:** artificial (In the social framing (n=707) the three options were avatars described as potentially helpful or hurtful project partners with programmed reward probabilities; in the non-social framing (n=831) they were card decks with no counterpart at all. The authors report no difference between framings.)

**Setting:** online

**Stimuli:** Card decks or avatar images, binary win/loss feedback

### Main results and effect sizes

- Paranoid individuals expected more task volatility: W = 275568, p < .001- Paranoia correlated with COVID-19 vaccine conspiracy belief: ρ = 0.42- Paranoia correlated with QAnon conspiracy belief: ρ = 0.30- Paranoia correlated with general conspiracy belief: ρ = 0.41- COVID-19 vaccine conspiracy belief correlated with μ₃⁰: ρ = 0.29- QAnon conspiracy belief correlated with μ₃⁰: ρ = 0.21- General conspiracy belief correlated with μ₃⁰: ρ = 0.17- Paranoia correlated with μ₃⁰: ρ = 0.24- Network size × assumed shared belief interaction on psychopathology: F(7, 195) = 4.03, p = .01- Paranoia × strong ties × assumed shared belief interaction on volatility: F(13, 189) = 3.97, p = .03- Reduced psychopathology model: Adjusted R² = 0.10, p < .001- Reduced volatility model: Adjusted R² = 0.16, p < .001

**Effect sizes:**

- Paranoid individuals expected more task volatility: W = 275568, p < .001- Paranoia correlated with COVID-19 vaccine conspiracy belief: ρ = 0.42- Paranoia correlated with QAnon conspiracy belief: ρ = 0.30- Paranoia correlated with general conspiracy belief: ρ = 0.41- COVID-19 vaccine conspiracy belief correlated with μ₃⁰: ρ = 0.29- QAnon conspiracy belief correlated with μ₃⁰: ρ = 0.21- General conspiracy belief correlated with μ₃⁰: ρ = 0.17- Paranoia correlated with μ₃⁰: ρ = 0.24- Network size × assumed shared belief interaction on psychopathology: F(7, 195) = 4.03, p = .01- Paranoia × strong ties × assumed shared belief interaction on volatility: F(13, 189) = 3.97, p = .03- Reduced psychopathology model: Adjusted R² = 0.10, p < .001- Reduced volatility model: Adjusted R² = 0.16, p < .001

### Source and target

| Role | Coded value |
|---|---|
| Source type | world [non-social] |
| Source content | outcome (win/loss feedback) [non-social] |
| Target type | world [non-social] |
| Target content | state (reward contingencies / volatility of environment) [non-social] |

## Algorithmic level

**Winning model:** HGF (3-level Hierarchical Gaussian Filter with softmax-mu03 response model; key parameter: μ₃⁰ = initial prior on volatility)

**Family:** hierarchical Gaussian filter

**Family, as the paper names it (from the paper):** HGF

**Class:** Belief updating (hierarchical prediction error learning)

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- μ₃⁰: initial prior belief on task volatility (key parameter related to paranoia) — mean fitted values not reported per group in this paper- Perceptual model parameters estimated individually for first half (trials 1–80) and second half (trials 81–160)- Specific parameter list (κ, ω, etc.) not enumerated in this paper; authors refer to prior work (Suthaharan et al., 2021; Reed et al., 2020) and the TAPAS/HGF toolbox v5.3.1

**Social parameter(s):** None explicitly designated as social. μ₃⁰ is domain-general; the authors argue paranoia (a social concern) is linked to domain-general volatility beliefs.

### Model comparison

- Only one model configuration reported:
- {"name": "3-level HGF with softmax-mu03", "family": "Hierarchical Gaussian Filter", "n_params": "not explicitly enumerated in paper", "metric": "N/A — single model"}

**Comparison metric:** N/A — only one model tested

**Fitting method:** Individual-level fit (parameters estimated individually per participant using TAPAS/HGF toolbox in MATLAB)

**Fitted data:** Choice behavior

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Yes |
| 2. Design good models | No |
| 3. Simulate, simulate, simulate | Partial |
| 4. Fit the parameters | Yes |
| 5. Check parameter recovery | Yes |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | Partial |
| 9. Analyze the winning model | Yes |
| 10. Report results transparently | Yes |

## Study methodology, limitations and future directions

**Study design:** mixed (social vs non-social task frame (avatars/partners vs card decks) in the probabilistic reversal learning task)

**Field of study:** Psychiatry / Computational psychiatry

**Method:** Behavioral / online

**Population:** clinical

**Sample size:** N = 1538 total. Social network study: n = 372 (310 low paranoia, 62 high paranoia); psychopathology subset: n = 203. Replication study: n = 1166 additional (combined: 831 nonsocial task, 707 social task; 1206 low paranoia, 332 high paranoia). Online participants via CloudResearch.

**Publication type:** peer-reviewed journal

**Preregistered:** Not reported

**Role of modeling:** mediator / correlate (The HGF-derived volatility prior mu0^3 correlated with paranoia and conspiracy endorsement; the paranoia-mu0^3 relationship was moderated by self-reported social network features (network size, strong ties, assumed shared belief), with paranoid individuals under a 'sacred canopy' expecting less volatility; frame (social vs non-social) showed no effect on parameters.)

**Code / repository:** not reported

**Limitations (from the paper):**

- Social network measures are all derived from egos expressing memories/attitudes/beliefs about self-reported alters — could not confirm alters' actual existence or beliefs
- correlative data — cannot make causal claims — would require time-series data
- homophily may explain network composition
- paranoia and conspiracies are not synonymous and may have unique predictors
- delusions may not merely be extreme conspiracy theorizing
- self-reference findings need replication in clinical populations

**Future directions (from the paper):**

- ascertain whether the alters do indeed share the ego's beliefs
- follow participants over time to capture connections forming and breaking
- replicate in patients with persecutory delusions
- characterize metrics as predictors of persecutory delusion in clinical high risk
- larger geographically stratified samples
- design belief-change message from strong ties assumed to share belief

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: none; target: none; context: none |
| Algorithmic | general; source+context |
| Neural | no imaging |

---

Study ID `a045db0b5ed502025_s1` · [Open this study on the review website](../index.html#paper/suthaharan2023a)
