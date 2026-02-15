# Question Paper Predictor

A Python app that predicts likely exam questions based on repeated patterns in the previous 10 years of question paper data.

## Features

- Asks for your exam name.
- Optionally asks for topics.
- Lets you select a question type (MCQ/Short/Long/all).
- Shows the most repeated and important questions.
- Suggests likely question paper pattern (question type split + top topics).

## Data model

The app reads from `data/questions.csv` with columns:

- `exam_name`
- `year`
- `question`
- `topic`
- `question_type`

Only the last 10 years of entries are used in predictions.

## Run

```bash
python app.py
```

## Test

```bash
pytest
```

## Add more previous year papers

Append rows to `data/questions.csv` for your exam. The predictor automatically recalculates repeated/important questions and paper pattern.
