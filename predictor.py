from __future__ import annotations

import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterable


DATA_PATH = Path("data/questions.csv")


@dataclass
class QuestionRecord:
    exam_name: str
    year: int
    question: str
    topic: str
    question_type: str


class QuestionPaperPredictor:
    def __init__(self, data_path: Path = DATA_PATH):
        self.data_path = data_path
        self.records = self._load_records()

    def _load_records(self) -> list[QuestionRecord]:
        if not self.data_path.exists():
            return []

        rows: list[QuestionRecord] = []
        with self.data_path.open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            for row in reader:
                rows.append(
                    QuestionRecord(
                        exam_name=row["exam_name"].strip(),
                        year=int(row["year"]),
                        question=row["question"].strip(),
                        topic=row["topic"].strip(),
                        question_type=row["question_type"].strip(),
                    )
                )
        return rows

    def _filter_recent(self, records: Iterable[QuestionRecord]) -> list[QuestionRecord]:
        current_year = datetime.now().year
        start_year = current_year - 9
        return [r for r in records if start_year <= r.year <= current_year]

    def predict_questions(
        self,
        exam_name: str,
        topics: list[str] | None = None,
        question_type: str | None = None,
        top_n: int = 10,
    ) -> list[dict]:
        filtered = [
            r
            for r in self.records
            if r.exam_name.lower() == exam_name.lower()
        ]
        filtered = self._filter_recent(filtered)

        if topics:
            wanted = {topic.lower() for topic in topics}
            filtered = [r for r in filtered if r.topic.lower() in wanted]

        if question_type:
            filtered = [
                r for r in filtered if r.question_type.lower() == question_type.lower()
            ]

        if not filtered:
            return []

        grouped: dict[str, dict] = defaultdict(
            lambda: {
                "count": 0,
                "years": set(),
                "topic": "",
                "question_type": "",
            }
        )
        for record in filtered:
            entry = grouped[record.question]
            entry["count"] += 1
            entry["years"].add(record.year)
            entry["topic"] = record.topic
            entry["question_type"] = record.question_type

        ranked = sorted(
            grouped.items(),
            key=lambda item: (item[1]["count"], len(item[1]["years"])),
            reverse=True,
        )

        total_years = max(1, len({r.year for r in filtered}))
        predictions = []
        for question, meta in ranked[:top_n]:
            frequency = meta["count"]
            year_coverage = len(meta["years"])
            importance_score = round((frequency / total_years) * 100, 1)
            predictions.append(
                {
                    "question": question,
                    "topic": meta["topic"],
                    "question_type": meta["question_type"],
                    "frequency": frequency,
                    "year_coverage": year_coverage,
                    "importance_score": importance_score,
                }
            )

        return predictions

    def suggest_paper_pattern(self, exam_name: str) -> dict:
        records = [
            r for r in self._filter_recent(self.records)
            if r.exam_name.lower() == exam_name.lower()
        ]

        if not records:
            return {
                "total_questions_analyzed": 0,
                "question_type_distribution": {},
                "top_topics": [],
            }

        type_counter = Counter(r.question_type for r in records)
        topic_counter = Counter(r.topic for r in records)

        return {
            "total_questions_analyzed": len(records),
            "question_type_distribution": dict(type_counter),
            "top_topics": topic_counter.most_common(5),
        }
