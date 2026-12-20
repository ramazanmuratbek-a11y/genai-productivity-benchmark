# Bank chat support · synthetic analysis with customer ratings

The study compares operator working minutes and quality-control scores in 1,400 fictional chats. Twenty fictional operators each contribute five AI-assisted and five manual chats per month, May through November 2026. One row is one checked chat. The setting and choice of measures reflect support practice. All quantitative observations were simulated.

## Reproduce

Use Python 3.12 in an isolated environment. From this directory run:

```sh
python -m pip install -r requirements.txt
python run_analysis.py
```

The second command executes all code cells, updates the notebook outputs, validates the CSV and writes the files under `results/`. It runs offline once the packages are available.

For Jupyter, download the [notebook](RM_bank_chat_final.ipynb) and the [22-column analysis CSV](bank_chat_qc_synthetic_2026.csv) into the same folder, keeping the CSV filename. Open the notebook from that folder and choose **Restart Kernel and Run All Cells**. Section 12 can also be rerun after the data preparation cells have created `df`.

The [21-column baseline CSV](../baseline/bank_chat_qc_synthetic_2026.csv) has the same filename and is used to regenerate customer scores. If you open it with the notebook, the first data-loading cell reports the file path and the missing `оценка_клиента_из_10` column.

[Data provenance and field definitions](DATA_PROVENANCE.md) explain the frozen baseline and scoring rules. Run python verify_analysis.py to regenerate the augmented CSV and check the notebook outputs against the committed results.

## Customer rating scenario

The baseline is the [21-column GitHub version at 47a038addd5e](https://github.com/ramazanmuratbek-a11y/genai-productivity-benchmark/tree/47a038addd5e343f4f1656bba1101883d582c064/bank_chat). The revised CSV adds only `оценка_клиента_из_10`. All 1,400 ratings are hypothetical. The separate field `удовлетворённость_ИИ_из_10` records the simulated operator rating of the tool and is empty in manual chats.

To regenerate the customer column from the frozen baseline in the full bundle, run from this directory using Python 3.12.16.

```sh
python add_customer_ratings.py ../baseline/bank_chat_qc_synthetic_2026.csv regenerated.csv
python -c "from pathlib import Path as P; assert P('regenerated.csv').read_bytes()==P('bank_chat_qc_synthetic_2026.csv').read_bytes()"
```

The generator uses scaled beta draws with parameters (3, 2) for AI and (2.6, 1.4) for manual. Within each mode it fixes the two endpoints, rounds to tenths, adjusts the total by random one-tenth steps in bounds, then shuffles across sorted chat IDs. Seeds are 64101 for AI and 64102 for manual. The 700 AI values span 6.0–8.5 and sum to 5250.0. The 700 manual values span 8.0–10.0 and sum to 6510.0. The difference of −1.8 is imposed. No customer was surveyed. These scores are excluded from the time model.

The original baseline is required only for optional regeneration. Reproducing the analysis starts with the extended CSV already in this folder. The 21 baseline columns are supplied as fixed synthetic inputs. Their original simulation code is outside this revision.

## Data and processing

The extended input is `bank_chat_qc_synthetic_2026.csv`. Its SHA-256 is recorded in `results/run_log.json`. All names and IDs are fictional. The notebook checks duplicate rows, conflicting IDs, chronology, numeric ranges, the 5 + 5 monthly balance, and blank operator tool ratings in manual chats. Operator work time = total chat duration minus waiting for the customer. A substantive template supplies a ready answer about the customer's issue. Greetings and farewells add two to the total template count.

The notebook exports one typed record per line to `results/synthetic_qc_records.jsonl`, preserving all 22 CSV fields, and reads it back for comparison. This is a row-level export of the synthetic CSV. Original conversations, prompts, AI responses and independent event traces were never collected. The run log records input identity, counts, validation and package versions.

## Results

| Quantity | Manual | AI-assisted |
|---|---:|---:|
| Chats | 700 | 700 |
| Mean operator working time, minutes | 14.65 | 13.35 |
| Mean total chat duration, minutes | 22.06 | 20.48 |
| Share handled in at most 15 working minutes | 53.9% | 82.9% |
| Mean grammar score, points out of 100 | 74.71 | 95.04 |
| Mean factual correctness, points out of 100 | 95.03 | 90.02 |
| Simulated customer rating out of 10 (fixed mean) | 9.30 | 7.50 |
| Operator tool rating out of 10 | N/A | 7.74 |

The primary contrast is AI minus manual. Averaging the paired differences across 20 operators gives −1.30 min/chat (paired t 95% interval −1.84 to −0.77). Eighteen operators have a lower mean working time with AI. Among chats with zero substantive templates, the observed difference is −4.89 minutes (187 assisted and 168 manual chats). The notebook includes the corresponding chart and distinguishes observed differences from model estimates.

OLS uses the AI indicator, number of substantive templates, their interaction, and categorical controls for operator, topic and calendar month. The AI contrast at k templates is the AI coefficient plus k times the interaction coefficient. The interaction is +2.13 minutes per template (95% interval +1.89 to +2.37). The adjusted AI contrast is −4.64 minutes at zero templates and +1.74 at three. At two templates its pointwise interval crosses zero. Training-sample R² = 0.500. Regression intervals use CR1 clustered by operator with t(19) reference values. The estimates at five templates have only 7 manual and 8 assisted chats. Treat the curve there cautiously.

## Figures and supporting outputs

The notebook contains 13 plots. In comparisons by mode, brick red denotes manual chats and green denotes AI-assisted chats. The two models use orange circles and gold diamonds. The paper uses the updated paired_time.png, template_checks.png and customer_ratings.png from results/.


- customer_ratings.csv, customer_frequency.csv and customer_ratings.png describe the fixed-mean scenario, using 0 for manual and 1 for assisted.
- paired_operators.csv and paired_time.png provide the paired comparisons. Leaving out one operator at a time gives differences from −1.39 to −1.12 min.
- template_checks.csv and template_checks.png compare the linear interaction with a categorical specification. The two models agree on direction at all six counts. All outputs are in the results directory.

- [Working-time distribution](results/active_time_ecdf.png) shows the percentage completed by each working-time threshold.
- [Adjusted AI contrast by template count](results/interaction_contrasts.png) shows point estimates and pointwise 95% intervals.
- `results/conditions.csv`, `zero_templates.csv`, `distribution.csv` and `interaction.csv` contain the underlying numbers. `by_tool.csv` and `by_experience.csv` describe secondary outcomes. All are in `results/`.
- `results/metrics.json` holds the primary paired estimate and interaction. The executed notebook retains the earlier figures and their outputs.

## Interpretation

The unit for the paired comparison is an operator. The 1,400 chats include repeated observations. Duration and quality ranges were chosen during simulation. Template count can also track topic and complexity. The fitted interaction illustrates those design choices. Inference on real bank performance requires independently observed chats and an appropriate study design.
