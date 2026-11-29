# Models and equations export

`models_and_equations.csv` has one row per study (698 studies; a paper with several studies has several rows).
It holds the model information and the categories used on the website, so that the models can be compared
and grouped without the website.

## Status of the equations

The equations were extracted from the full texts and supplements by language-model agents. Each row has an
`equation_status`:

- `extracted, not yet verified`: an equation was extracted and has not yet been checked against the paper by a
  second pass. Check it against the paper before deriving anything from it.
- `missing`: no update equation was extracted (83 studies). The paper or its supplement has to be read.

`equation_note` says where in the paper the equation was found, or why it could not be.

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
| equation_note, equation_status | Where the equation came from, and whether it has been verified (see above). |

Values `N/A` and `NA` are real codes and not missing data.
