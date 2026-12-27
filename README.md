# Support Ticket Triage Engine

**AI Engineering Lab 01 — Python Fundamentals and Engineering Logic**

A lightweight, rule-based customer support ticket analyzer that automatically categorizes support requests by priority and generates a summary report. The project demonstrates how core Python programming concepts can be applied to a practical AI engineering problem before introducing machine learning or external AI services.

## Overview

Support teams often receive multiple requests that differ in urgency. Manually inspecting each ticket makes prioritization repetitive and can delay attention to critical incidents.

This project implements a deterministic triage workflow that:

- Examines each ticket's service outage status and the number of hours it has been open.
- Classifies tickets as **urgent**, **high**, or **normal** priority.
- Aggregates the number of tickets in each priority category.
- Calculates the proportion of urgent tickets.
- Presents a concise report through the terminal.

The implementation deliberately uses transparent business rules rather than a trained machine learning model. This makes its decisions easy to understand, test, and extend.

## Learning Objectives

- Practice Python dictionaries, lists, and Boolean expressions.
- Build conditional logic with `if`, `elif`, and `else`.
- Iterate over structured records and aggregate results.
- Decompose a problem into reusable functions with distinct responsibilities.
- Translate business requirements into deterministic classification rules.
- Handle an empty input collection and test decision boundaries.
- Develop an engineering mindset focused on readable, testable code.

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python 3.12+ | Core implementation |
| Python standard library | Data processing and reporting |
| `unittest` | Automated unit tests |
| Git / GitHub | Source control and portfolio documentation |

No third-party packages, model downloads, GPU, API keys, or cloud services are required.

## System Architecture

```mermaid
flowchart TD
    A["Customer support tickets<br/>List of dictionaries"] --> B["analyze_tickets()"]
    B --> C["Process each ticket"]
    C --> D["classify_priority()"]
    D --> E{"Service down OR<br/>hours open ≥ 24?"}
    E -->|Yes| F["urgent"]
    E -->|No| G{"Hours open ≥ 8?"}
    G -->|Yes| H["high"]
    G -->|No| I["normal"]
    F --> J["Collect classification and update counters"]
    H --> J
    I --> J
    J --> K["Aggregated ticket results"]
    K --> L["print_report()"]
    L --> M["Terminal report:<br/>ticket priorities, counts, urgent rate"]
```

The analyzer separates classification, aggregation, and presentation, making individual responsibilities easier to test and modify.

## Input Data

Each support ticket is represented by a Python dictionary with these fields:

| Field | Type | Description |
| --- | --- | --- |
| `id` | `str` | Unique ticket identifier |
| `subject` | `str` | Short description of the support request |
| `hours_open` | Number | Elapsed hours since the ticket was opened |
| `service_down` | `bool` | Whether the affected service is unavailable |

Example input (illustrative record using the lab's schema):

```python
ticket = {
    "id": "T-001",
    "subject": "Service unavailable",
    "hours_open": 2,
    "service_down": True,
}
```

Although this example has been open for only two hours, it is classified as urgent because its service is down. The subject provides ticket context but is not used by the priority rules.

## Priority Classification Rules

Rules are evaluated in the following order:

| Priority | Condition |
| --- | --- |
| Urgent | Service is down **or** ticket has been open for at least 24 hours |
| High | No outage and ticket has been open for at least 8 but less than 24 hours |
| Normal | No outage and ticket has been open for less than 8 hours |

A service outage takes precedence over ticket age. A ticket open for exactly 24 hours is urgent, while one open for exactly 8 hours without an outage is high priority.

```mermaid
flowchart TD
    A["Incoming ticket"] --> B{"Is service down<br/>or hours_open ≥ 24?"}
    B -->|Yes| U["URGENT"]
    B -->|No| C{"hours_open ≥ 8?"}
    C -->|Yes| H["HIGH"]
    C -->|No| N["NORMAL"]
```

## Project Structure

```text
ai-ticket-triage/
├── ticket_triage.py
├── test_ticket_triage.py
└── README.md
```

| File | Responsibility |
| --- | --- |
| `ticket_triage.py` | Ticket classification, batch analysis, and report generation |
| `test_ticket_triage.py` | Unit tests for priority rules, batch analysis, and empty input |
| `README.md` | Project documentation and execution instructions |

## Core Functions

| Function | Responsibility |
| --- | --- |
| `classify_priority(ticket)` | Evaluates one ticket and returns its priority category |
| `analyze_tickets(ticket_list)` | Processes a collection of tickets, builds classification results, and aggregates counts by priority |
| `print_report(results, counts)` | Displays the individual classifications, aggregate totals, and urgent-ticket rate |

The analyzer processes tickets in a linear traversal. The rule evaluation for each ticket takes constant time, so classification and aggregation require O(n) time for n tickets. The per-ticket results require O(n) additional space, while the three priority counters require constant space.

## Getting Started

### Prerequisites

- Python 3.12 or later
- A terminal or command prompt

Navigate to the repository directory containing `ticket_triage.py`.

### Run the application

```bash
python ticket_triage.py
```

On systems where Python 3 is available under the `python3` command, use:

```bash
python3 ticket_triage.py
```

No dependency installation is needed for this lab.

## Example Results

The original lab includes four sample tickets. Their expected classification results are:

| Ticket ID | Predicted priority |
| --- | --- |
| T-101 | urgent |
| T-102 | high |
| T-103 | normal |
| T-104 | urgent |

The resulting report contains the following totals:

| Metric | Value |
| --- | ---: |
| Total tickets | 4 |
| Urgent tickets | 2 |
| High-priority tickets | 1 |
| Normal tickets | 1 |
| Urgent-ticket rate | 50.0% |

The urgent rate is calculated as the number of urgent tickets divided by the total number of tickets, multiplied by 100. Empty input must be handled without dividing by zero.

These figures describe the four sample records, not predictive accuracy or measured performance on a real customer support dataset.

## Automated Testing

Run the test suite from the project root:

```bash
python -m unittest -v
```

The original lab defines six test cases:

| Test scenario | Expected behavior |
| --- | --- |
| Service outage | Classify as urgent even when the ticket is newly opened |
| 24-hour boundary | Classify as urgent |
| 8-hour boundary | Classify as high when there is no outage |
| 7-hour case | Classify as normal when there is no outage |
| Batch classification | Aggregate two urgent, one high, and one normal ticket |
| Empty input | Handle an empty collection safely |

The original lesson reported six passing tests under Python 3.12.16. Results should be reproduced locally using the command above.

## AI Engineering Relevance

This lab provides a foundation for developing AI systems by demonstrating practices that remain important as projects become more complex:

- **Business logic:** Convert real-world requirements into explicit, executable rules.
- **Structured input:** Organize records using a consistent data representation.
- **Separation of concerns:** Isolate decision logic, batch processing, and reporting.
- **Deterministic baselines:** Establish an interpretable rule-based approach before introducing more sophisticated models.
- **Testing:** Validate edge cases and ensure classification behavior remains consistent during future changes.
- **Efficiency:** Process an input collection with a simple linear traversal.

The same basic architecture can later support a trained ticket classifier or an AI agent that suggests actions for human review.

## Limitations

- Priority is determined by fixed rules rather than learned from historical data.
- The sample dataset is small and illustrative.
- Ticket subjects are stored but are not analyzed for semantic meaning.
- The lab does not include persistent storage, model training, a web API, or deployment infrastructure.
- The priority thresholds are educational examples, not validated service-level agreements.
- Comprehensive schema validation and additional error handling would be useful before production use.

## Future Improvements

Potential extensions (not implemented in Lab 01):

- Add input validation and configurable priority thresholds.
- Read ticket records from CSV or JSON files.
- Store analysis results in a database.
- Introduce logging and configurable service-level agreements.
- Compare the rule-based baseline with an NLP classification model using labeled support tickets.
- Expose classification through a FastAPI service.
- Integrate the classifier into an agentic support workflow with human approval for consequential actions.
- Add continuous integration to run the test suite on each change.

## Author

**Surya Sai Kadali**

AI Engineering Labs — Python, Machine Learning, and Agentic AI Engineering

[GitHub](https://github.com/suryasai99)
