# Models and equations export

`models_and_equations.csv` has one row per study (698 studies; a paper with several studies has several rows).
It holds the model information and the categories used on the website, so that the models can be compared
and grouped without the website.

## Status of the equations

The equations were extracted from the full texts and supplements by language-model agents, and then checked a
second time against the papers (December 2026), symbol by symbol, by a separate agent per study. Each row has an
`equation_status`:

| Status | Studies | Meaning |
|---|---|---|
| verified | 585 | The extracted equation matches the paper (notation differences only). |
| corrected | 38 | The extracted equation was wrong or incomplete and was replaced from the paper. |
| filled | 28 | No equation had been extracted; it was found in the paper or supplement. |
| not_in_paper | 32 | The paper states no equations; `verification_note` describes the model in words. |
| no_access | 15 | The equations are only in a supplement or image that could not be obtained. |

`verification_confidence` is high (594), medium (81) or low (23). Medium and low mean that part of an equation was
reconstructed from the text, that the paper is internally inconsistent (for example the main text and a supplementary
table name different winning models), or that the winning model is not clearly identified. The reason is in
`verification_note`. Equations that contain an apparent typo in the paper are reproduced as printed, and the note says
so. `symbols` defines each symbol, `choice_rule` gives the response rule where the paper states it, and
`equation_location` says where in the paper the equations are.

## Columns

| Column | Meaning |
|---|---|
| study_id, citation, title, year, doi | Identification. `study_id` ends in `_s1`, `_s2` ... for studies within one paper. |
| task_family, task_description | Task category and a short description of the task. |
| topic_broad, topic_mid, topic_narrow | Topic coding at three levels; several topics are separated by semicolons. |
| source_type, target_type | Who or what people learned from (source) and about (target): self, other, group, social structure, world. |
| setting_copresence, setting_audience, setting_joint | Setting: another person present, being watched or evaluated, a joint task or shared payoff (yes/no). |
| partner_type, agent_constellation | Whether the partner was a real person, a confederate or an artificial agent; dyad, group or other. |
| goal_prediction ... goal_action_policy | Computational goal of the task (1 = present): prediction, inference, simulation or planning, evaluation, rule acquisition, action or policy selection. |
| population_class, definition_category | Population, and the paper's own definition of social learning, coded into categories. |
| learning_algorithm_class | Winning model's class (for example model-free RL, Bayesian, model-based). |
| model_family, model_extensions | Mathematical family of the winning model (for example Rescorla-Wagner or delta rule, hierarchical Gaussian filter) and the extensions added to it (for example a social bonus term). |
| winning_model, models_compared, model_params, winner_param_list | The winning model as the paper describes it, all models compared, and its parameters. |
| social_param_slot, social_param_slot_secondary, social_param_kind, social_param_note | The model component through which the social variable enters: prior, learning_rate, prediction_error, value, integration_weight, decision, uncertainty, recursion, belief_state, source_model, none. `kind` says whether the term exists because of the social element (structural) or is a standard parameter applied to social information (generic_on_social). |
| update_equation, update_equation_tex | The winning model's update rule, as plain text and as LaTeX. |
| social_term_equation, social_term_equation_tex | The part of the model where the social variable enters, as plain text and as LaTeX. |
| choice_rule, choice_rule_tex | The response rule (for example a softmax with inverse temperature), where the paper states it. |
| symbols | Definition of every symbol used in the equations. |
| equation_location, verification_confidence, verification_note | Where the equations are in the paper, the confidence of the check, and notes on reconstructions, inconsistencies or typos in the paper. |
| equation_note, equation_status | Notes from the first extraction, and the result of the check (see above). |

Values `N/A` and `NA` are real codes and not missing data.
