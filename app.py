from predictor import QuestionPaperPredictor


def run() -> None:
    predictor = QuestionPaperPredictor()

    print("=== Exam Question Predictor (10-Year Analyzer) ===")
    exam_name = input("What's your exam? ").strip()
    if not exam_name:
        print("Exam name is required.")
        return

    topics_raw = input("Enter topics (optional, comma-separated): ").strip()
    topics = [topic.strip() for topic in topics_raw.split(",") if topic.strip()]

    question_type = input("Question type (all/MCQ/Short/Long) [all]: ").strip() or "all"
    selected_type = None if question_type.lower() == "all" else question_type

    predictions = predictor.predict_questions(
        exam_name=exam_name,
        topics=topics if topics else None,
        question_type=selected_type,
        top_n=10,
    )
    paper_pattern = predictor.suggest_paper_pattern(exam_name)

    print("\n--- Likely Question Paper Pattern ---")
    print(f"Total questions analyzed: {paper_pattern['total_questions_analyzed']}")
    print("Question type distribution:")
    for qtype, count in paper_pattern["question_type_distribution"].items():
        print(f"  - {qtype}: {count}")

    print("Top topics:")
    for topic, count in paper_pattern["top_topics"]:
        print(f"  - {topic}: {count} questions")

    print("\n--- Most Repeated & Important Questions ---")
    if not predictions:
        print("No matching data found in the last 10 years for this exam/topic filter.")
        return

    for index, row in enumerate(predictions, start=1):
        print(f"{index}. {row['question']}")
        print(
            f"   Topic: {row['topic']} | Type: {row['question_type']} | "
            f"Frequency: {row['frequency']} | Year coverage: {row['year_coverage']} | "
            f"Importance: {row['importance_score']}%"
        )


if __name__ == "__main__":
    run()
