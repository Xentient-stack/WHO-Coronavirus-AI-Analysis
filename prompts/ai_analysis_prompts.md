# Reusable AI Prompt Pipeline for Public Health Data

## 1. Data Cleaning & Validation Prompt
> "Act as a public health epidemiologist. Review the attached CSV containing [disease] indicators. Identify missing values, inconsistent date formats, duplicate entries, and outlier figures. Output a step-by-step cleaning checklist before running any calculations."

## 2. Automated Executive Brief Prompt
> "Using the summarized dataset below, generate a 3-bullet public health brief comparing Case Fatality Rate (CFR), transmission mode, and total mortality burden. Keep claims strictly grounded in the provided numbers and flag any limitations (e.g., underreporting or differing surveillance periods)."

## 3. Fact-Checking / Hallucination Audit Prompt
> "Audit the generated epidemiological summary above against the raw CSV. Flag any statistic, percentage, or causal claim that is not directly supported by the source data."
