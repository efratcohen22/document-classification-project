# Document Classification

A Python script that sorts documents into **Sensitive**, **Internal**, or **Public** using keyword rules, then writes a CSV report and a chart.

![Report for the three sample documents](./classification_report.png)

## How it works

```mermaid
flowchart LR
    Docs["documents/<br/>PDF, DOCX, TXT"] --> Text["Extract text"]
    Text --> Rules["Match keywords"]
    Rules --> CSV["classification_results.csv"]
    Rules --> Chart["classification_report.png"]
```

Rules apply in order, and the first match wins:

1. Any sensitive keyword (for example "social security" or "confidential") marks the file **Sensitive**.
2. Otherwise, any internal keyword (for example "employee" or "budget") marks it **Internal**.
3. Otherwise, any public keyword (for example "press release") marks it **Public**.
4. With no match, the file defaults to **Internal**, the safer choice.

Files that cannot be read are reported as **Unknown**.

## Run

Requires Python 3.11 or later.

```bash
python -m venv .venv
.venv\Scripts\activate        # macOS and Linux: source .venv/bin/activate
pip install -r requirements.txt
python document_classifier.py
```

Put your own files in `documents/`. The three included samples are fictional, including the ID and card numbers. Output for them:

```
Processed: confidential_report.txt -> Sensitive
Processed: press_release.txt -> Public
Processed: team_meeting.txt -> Internal
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

The tests cover the keyword rules, their order, text extraction from TXT, PDF, and DOCX files, unreadable files, and the CSV output. GitHub Actions runs them on every pull request.

## Limitations

- Keywords are matched as plain text, so "private garden" counts as sensitive.
- Accuracy has not been measured on real documents.
- Legacy `.doc` files are listed as supported in the code, but the Word library reads only `.docx`, so they are reported as Unknown.
