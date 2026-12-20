# Complexity Translator

A lightweight Python prototype that converts formal policies (such as university admissions rules and employment probation terms) into an executive summary, plain-language wording, verification action steps, and critical alerts.

## Architecture
- samples.json: Sample English policy inputs for admissions and employment.
- app.py: Modular text parsing (re), limit extraction, empty-input guards, and console output runner.
- README.md: Project overview, usage instructions, and limitations.

## Quick Start
git clone https://github.com/afrahhfares/complexity-translator.git
cd complexity-translator
python app.py

## Limitations & Disclaimer
- Rule-based extraction relies on explicit patterns (dates, percentages, sentence boundaries) and does not replace legal or HR review.
