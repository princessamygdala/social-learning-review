# Ohnishi & Manchanda (2016)

**Consumers' social learning about videogame consoles through multiple website browsing**

Onishi, H. (2018). Consumers' social learning about videogame consoles through multiple website browsing. *Journal of Systems Science and Information*, *6*(6), 495-511. https://doi.org/10.21078/JSSI-2018-495-17

2016 · preprint / working paper (marked "preliminary version – please do not circulate, " august 2016). · [DOI: 10.21078/JSSI-2018-495-17](https://doi.org/10.21078/JSSI-2018-495-17)

Verification: RA verified: not yet · Author verified: not yet

Fields flagged low or medium confidence by the extraction: 4

Tags: preprint, behavioral, Healthy adults, Psychology

Labels: fields marked "LLM generated" were written or categorized for this review by a language model; fields marked "from the paper" are taken from the paper. Unlabeled fields are extracted facts such as a sample size or a method.

## Summary

**Takeaway (LLM generated):** The contribution is a framework for treating everyday browsing as observable social learning, with socially and individually acquired beliefs entering purchase decisions differently. The authors state that estimation is only preliminary and the full model was not fitted, so the empirical claim should be treated as provisional.

**Research question (LLM generated):** Whether browsing online community sites reflects a distinct socially acquired belief about product quality that predicts what consumers later buy.

**Study focus (LLM generated):** Consumer social learning about product quality (videogame consoles) via online community browsing and its relationship to purchase decisions.

**Task description:** Consumers in a Japanese clickstream panel browse videogame-related websites (community-based and non-community) over a 9-month pre-launch period (April–December 2006). Their pageview behavior is modeled as reflecting dual learning processes (social and cognitive), and product ownership (Wii, PS3, both, or other) is observed via a post-launch survey.

## Agent loop: Y = f(X; θ)

| Part | This study |
|---|---|
| f, model | Bayesian belief updating (generic) |
| θ, parameters | proposed model not estimated; preliminary hierarchical Bayes regressions (two pageview equations with 16 coefficients each; multivariate probit purchase model with 9 coefficients) |
| θ, social parameter | ω |
| Y, fit to | Choice behavior (purchase decisions) + browsing behavior (pageview counts). |

## Computational level

**Players:** Single agent (consumer), multi-target (2 products: Wii, PS3; passive social environment via community websites).

**Agent constellation:** Group [medium confidence] (Social learning is operationalized via aggregate community-website pageview behavior, a proxy for exposure to many anonymous other consumers, rather than a specified network/graph of who is connected to whom. Closest fit is Group (crowd-level social exposure) rather than Network, since tie structure between individual consumers is not modeled.)

**Topic (LLM generated):** Learning strategies, modalities and selection; Advice, instruction and communicated information; Individual versus social learning trade-off; Social cue integration [low confidence]

**Agent goal:**

- Inference: Inferring the true quality of the Wii and the PS3 before launch, from noisy signals attributed to community-site browsing (social belief) and to other videogame-site browsing (cognitive/reason-based belief).
- Evaluation: Forming an overall valuation of each console by combining the correlated social and reason-based quality beliefs, which then enters the purchase utility.
- Action / policy: Choosing which console to own (Wii, PS3, both, or another console), observed once in a post-launch survey.

**Partner type:** human (Other consumers posting on Japanese videogame community websites (bulletin boards, user review systems). They are never identified, and no interaction or message content is observed; exposure is inferred from pageview counts.)

**Setting:** digital platform

**Stimuli:** Videogame website pageviews, TV advertising GRPs, public relations events, product prices.

### Main results and effect sizes

- Main Results:
- Wii PRs have largest positive impact on community-based pageviews (β = 0.048, 99% HPDI significant)
- PS3 console GRPs positively correlated with community-based pageviews (β = 0.001, 95% HPDI significant)
- Social belief positively predicts purchase choice utility (β = 0.000070, 95% HPDI significant)
- Cognitive belief has negative linear effect on purchase (β = −0.000336, 99% HPDI significant) but positive quadratic effect (β = 0.000024, 95% HPDI significant), suggesting risk-taking/U-shaped relationship
- Cumulative PRs positively predict purchase (β = 0.003479, 95% HPDI significant)
- Note: Only preliminary results reported; full model results "have not been obtained yet" (authors' own words)

**Effect sizes:**

- Main Results:
- Wii PRs have largest positive impact on community-based pageviews (β = 0.048, 99% HPDI significant)
- PS3 console GRPs positively correlated with community-based pageviews (β = 0.001, 95% HPDI significant)
- Social belief positively predicts purchase choice utility (β = 0.000070, 95% HPDI significant)
- Cognitive belief has negative linear effect on purchase (β = −0.000336, 99% HPDI significant) but positive quadratic effect (β = 0.000024, 95% HPDI significant), suggesting risk-taking/U-shaped relationship
- Cumulative PRs positively predict purchase (β = 0.003479, 95% HPDI significant)
- Note: Only preliminary results reported; full model results "have not been obtained yet" (authors' own words)

### Source and target

| Role | Coded value |
|---|---|
| Source type | group (other consumers on community websites) [social] |
| Source content | state (aggregated opinions/information about product quality) [social] |
| Target type | world (product quality of videogame consoles) [non-social] |
| Target content | state (perceived product quality beliefs — cognitive and social) [non-social] |

## Algorithmic level

**Winning model:** Bivariate Bayesian learning model (dual process: cognitive + social beliefs, correlated updating) combined with multivariate probit purchase choice. Preliminary estimation only — full model not yet fitted.

**Family:** Bayesian belief updating (generic)

**Family, as the paper names it (from the paper):** Bayesian belief updating

**Class:** Belief updating / quality learning.

**MB / MF / Bayesian:** Bayesian

**Learning algorithm class (LLM generated):** Bayesian or probabilistic inference

**Parameters** ([S] marks a social parameter):

- c⁰_j: initial prior belief mean about product j quality
- σ²_C0: variance of initial cognitive belief
- σ²_c0: variance of initial belief mean across consumers
- σ²_C: signal noise variance (cognitive)
- σ²_D: signal noise variance (social)
- d⁰_j: social belief offset [S]
- ω: weight combining cognitive and social beliefs into overall quality [S] (0 ≤ ω ≤ 1)
- θ₁, θ₂: coefficients on quality belief (linear, quadratic) in utility
- γ₁ (Price), γ₂ (CumAd), γ₃ (CumPR): utility function coefficients
- δ: complementarity parameter between products
- β₀, β₁, β₂: coefficients for seasonal, TV ads, PRs in pageview equations
- σ₁², σ₂², ρ₁₂: persistent taste parameters

**Update rule (LLM generated):**

```text
Section 3.1, Eq. (6) (single-process case, p. 12): C̃_ijt ~ N(C̄_ijt, σ_Cijt), where C̄_ijt = σ_Cijt [ (1/σ_Cij(t−1)) C̄_ij(t−1) + (t/σ_C²) Ĉ_ij(t) ] and σ_Cijt = [ 1/σ_Cij(t−1) + t/σ_C² ]^{−1}; bivariate extension Eq. (12) (p. 14): (C̃_ijt, D̃_ijt)' ~ MVN(m_ijt, Σ_ijt), m_ijt = Σ_ijt [ Σ_0^{−1} m_0 + t Σ^{−1} Ẑ_ijt ], with m_0 = (c⁰_j, c⁰_j + d⁰_j)' and Ẑ_ijt = (Ĉ_ij(t), D̂_ij(t))' (signal estimates from the pageview regressions, Eq. 11)
```

**Social term (LLM generated):**

```text
Eq. (7) (p. 13): D_ij = C_ij + d_j (social belief = cognitive belief + offset); signals Eq. (9): S^D_ijt ~ N(D_ij, σ_D²) from community-website pageviews; purchase utility Eq. (13) (p. 15): Q_ijT = ω C_ijT + (1 − ω) D_ijT, 0 ≤ ω ≤ 1, 'the mean of overall quality beliefs ... a convex combination of the mean of the cognitive beliefs and the mean of the social beliefs'
```

**Social parameter(s):** ω — weight parameter determining relative contribution of social vs. cognitive belief to overall quality belief (Q_ijT = ω·C_ijT + (1−ω)·D_ijT); d⁰_j — social belief offset from cognitive belief.

**Social parameter, fitted value:** ω

**Comparison metric:** None reported. No formal model comparison (BIC, AIC, etc.) was conducted.

**Fitting method:** Group-level fit / hierarchical Bayes estimation (simulated maximum likelihood described for full model; MCMC with 50,000 runs and 25,000 burn-ins for preliminary model).

**Fitted data:** Choice behavior (purchase decisions) + browsing behavior (pageview counts).

### Wilson and Collins (2019) checklist

| Rule | Score |
|---|---|
| 1. Design a good experiment | Partial |
| 2. Design good models | Partial |
| 3. Simulate, simulate, simulate | No |
| 4. Fit the parameters | Partial |
| 5. Check parameter recovery | No |
| 6. Check model recovery | No |
| 7. Fit real data and compare models | No |
| 8. Validate the winning model | No |
| 9. Analyze the winning model | Partial |
| 10. Report results transparently | No |

## Implementation level

**fMRI model type:** None.

**Analysis type:** N/A.

**Contrasts:**

- N/A.

**Key regions:** N/A.

### Peak coordinates (MNI)

N/A.

## Study methodology, limitations and future directions

**Study design:** observational

**Field of study:** Psychology

**Method:** Behavioral (clickstream panel data + survey; no neuroimaging).

**Population:** healthy adults

**Sample size:** N = 1,078 panelists (from 7,053 survey respondents who owned videogame consoles and visited videogame websites ≥2 pageviews during April–December 2006). Demographics: Japanese consumers; no age/gender breakdown reported for analysis sample.

**Publication type:** preprint / working paper (marked "preliminary version – please do not circulate, " august 2016).

**Preregistered:** Not reported.

**Role of modeling:** characterization (Observational clickstream-panel study; Bayesian learning model described consumers' evolving cognitive/social beliefs, with marketing actions (TV ads, PR) entered as observed correlates rather than experimental manipulations.)

**Code / repository:** not reported

**Limitations (from the paper):**

None recorded.

**Future directions (from the paper):**

- Results from the proposed full model have not been obtained yet. We also need to assess the full results in further research.

## Social-specificity profile

How specifically social this study is at each of Marr's three levels (LLM generated). Computational: whether the source, target and context are social. Algorithmic: whether the model uses a general mechanism, a social parameter, or a distinct social structure. Neural: whether social signals are carried by shared, dedicated, or dissociated brain systems.

| Level | Coding |
|---|---|
| Computational | source: social; target: not coded; context: none |
| Algorithmic | parametric; source |
| Neural | no imaging |

## Fields flagged low or medium confidence

- `winning_model`: LOW confidence — the proposed full model was never estimated; only a preliminary simplified version was run.
- `effect_size`: LOW confidence — only Bayesian posterior means with HPDIs reported; no standardized effect sizes.
- `learning_mode`: MEDIUM confidence — "social learning" is defined differently here (marketing/consumer behavior) than in computational psychiatry.
- `model_params`: MEDIUM confidence — full parameter list described for proposed model, but fitted values only available for preliminary model.

---

Study ID `a3cd58a7f769db5a7_s1` · [Open this study on the review website](../index.html#paper/onishi2016a)
