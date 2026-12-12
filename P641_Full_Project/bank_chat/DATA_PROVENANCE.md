# Data provenance and reproduction

The benchmark contains synthetic records for 1,400 chats with 20 fictional operators. It covers May–November 2026 and has 35 chats per operator in each condition. Every operator has five manual and five AI-assisted chats in each month. The panel contains ten topics. Operator names, chat times, tool labels and quality scores are fictional. No conversations, prompts, customer surveys or model executions were collected.

## Baseline and derived files

| File | Role | Provenance |
|---|---|---|
| [21-column baseline](../baseline/bank_chat_qc_synthetic_2026.csv) | Fixed input for the optional customer-score generator | Matches the [original GitHub CSV](https://github.com/ramazanmuratbek-a11y/genai-productivity-benchmark/blob/47a038addd5e343f4f1656bba1101883d582c064/bank_chat/bank_chat_qc_synthetic_2026.csv) |
| [22-column analysis CSV](bank_chat_qc_synthetic_2026.csv) | Input for the final notebook | Original fields and row order preserved. One synthetic customer score appended per chat |
| [JSONL rows](results/synthetic_qc_records.jsonl) | Typed export of the analysis CSV | Created by the notebook and checked by reading it back |
| [Run log](results/run_log.json) | File digest, environment and validation results | Created by the notebook when the analysis runs |

The 21-column file is the earliest verified input for this revision. The upstream program that generated those 21 columns was unavailable for verification. The reproducible chain starts from that file. The JSONL exports simulated rows and contains no original messages or raw system events.

| Version | SHA-256 |
|---|---|
| Baseline | 39ec50492f5aa3f95f6b9e99f90396d0f37c502508af0eef2b02ee9f27b8d13e |
| Analysis CSV | 562f0f961a7d06f604a5cbb13c36aa9a9f1fa2f6572ac1abad1502187948fc70 |

## How to read the columns

| Fields | Meaning and checks |
|---|---|
| Chat ID, employee ID and name, hire date, tenure and tenure group | One row per chat. Employee IDs repeat. Hire dates and names identify fictional operators. The notebook groups the recorded tenure into up to 6, over 6 through 12, and over 12 through 24 months. |
| Chat opening, closing and QC timestamps, topic | Local timestamps as recorded. The notebook checks that elapsed minutes equal closing minus opening time and that QC occurs after closing. |
| AI indicator and tool | Assisted or manual. The tool label is populated with a simulated tool in assisted chats. Manual rows use the label for no tool. |
| Substantive and total template counts | Substantive templates contain case-related content. Total count adds two for greeting and closing. |
| Elapsed, waiting and active minutes | Active minutes equal elapsed minus customer waiting. The elapsed range is 10–35 minutes for manual chats and 15–25 for assisted chats. The waiting range is 5–10 minutes in both scenarios. |
| Grammar and factual correctness | Synthetic scores on a 0–100 scale. Grammar uses 70–80 for manual and 90–100 for assisted chats. Correctness uses 90–100 and 85–95, respectively. |
| Operator rating of the AI tool | A synthetic score out of 10. Blank in all 700 manual chats. |
| Data type and customer rating of the reply | All rows are marked synthetic. The customer rating is present in all 1,400 chats. |

## Generate the customer-score column

[add_customer_ratings.py](add_customer_ratings.py) verifies the baseline checksum. It groups rows by AI indicator, then sorts each group by chat ID before assigning ratings. Within each group it reserves both endpoints, draws scaled beta values, rounds to tenths, adjusts the total in steps of 0.1 and shuffles the assigned scores. It preserves the original row order in the output.

| Condition | Range | Beta parameters | Seed | Target mean |
|---|---:|---|---:|---:|
| Manual | 8.0–10.0 | 2.6, 1.4 | 64102 | 9.3 |
| AI-assisted | 6.0–8.5 | 3, 2 | 64101 | 7.5 |

These means were assigned by design. The rating gap describes the scenario. The timing model excludes the customer rating.

From the bank-chat directory with the dependencies installed, run:

    python add_customer_ratings.py ../baseline/bank_chat_qc_synthetic_2026.csv regenerated.csv
    python verify_analysis.py

The verifier uses a temporary directory. It regenerates the augmented CSV and runs the notebook from a clean results directory. It compares the resulting tables, metrics and JSONL with the committed files. It also checks the run log and verifies that each expected PNG was produced. Figure pixels can vary with fonts and plotting environments.
