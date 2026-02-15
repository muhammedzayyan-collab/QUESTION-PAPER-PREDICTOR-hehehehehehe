from predictor import QuestionPaperPredictor


def test_predicts_repeated_questions():
    predictor = QuestionPaperPredictor()
    result = predictor.predict_questions("UPSC Prelims GS", top_n=3)

    assert result
    assert result[0]["frequency"] >= result[-1]["frequency"]


def test_filters_by_topic_and_type():
    predictor = QuestionPaperPredictor()
    result = predictor.predict_questions(
        "UPSC Prelims GS", topics=["Polity"], question_type="MCQ"
    )

    assert result
    assert all(item["topic"] == "Polity" for item in result)
    assert all(item["question_type"] == "MCQ" for item in result)


def test_pattern_summary_has_counts():
    predictor = QuestionPaperPredictor()
    summary = predictor.suggest_paper_pattern("JEE Main Physics")

    assert summary["total_questions_analyzed"] > 0
    assert "MCQ" in summary["question_type_distribution"]
