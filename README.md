# Transcript Normalization & QC Toolkit

A rule-based demonstration for reviewing already-transcribed text. Uses synthetic examples and transparent rules.

**Not a transcription engine:** it does not invent, remove or paraphrase words. Human review is required for ambiguous cases.

## Run
```bash
python normalize.py data/sample.json --output report.json
python -m unittest discover -s tests -v
```
Python 3.9+, standard library only.
