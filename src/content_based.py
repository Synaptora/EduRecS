import unicodedata
import argparse
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


DATA_PATH = Path("data/processed/courses.jsonl")

def normalize_name(name: str) -> str:
    """Normalize course names for duplicate filtering."""

    name = unicodedata.normalize("NFKC", name)

    return " ".join(name.casefold().split())
class ContentBasedRecommender:
    """Recommend similar courses using textual metadata."""

    def __init__(self, path: Path):

        if not path.is_file():
            raise FileNotFoundError(path)

        with path.open("r", encoding="utf-8") as file:

            self.courses = [
                json.loads(line)
                for line in file
                if line.strip()
            ]

        if not self.courses:
            raise ValueError("Course dataset is empty")

        self.course_index = {
            course["course_id"]: index
            for index, course in enumerate(self.courses)
        }

        self.vectorizer = TfidfVectorizer(
            analyzer="char",
            ngram_range=(2, 4),
            max_features=50000
        )

        texts = [
            course["text"]
            for course in self.courses
        ]

        self.course_vectors = (
            self.vectorizer.fit_transform(texts)
        )


    def recommend(self, course_id: str, top_k: int = 5):

        if course_id not in self.course_index:
            raise ValueError(f"Unknown course ID: {course_id}")

        if top_k < 1:
            raise ValueError("top_k must be positive")

        index = self.course_index[course_id]

        similarity_scores = cosine_similarity(
            self.course_vectors[index],
            self.course_vectors
        ).flatten()

        ranked_indices = similarity_scores.argsort()[::-1]

        recommendations = []
        seen_names = set()

        selected_name = normalize_name(
            self.courses[index]["name"]
        )

        seen_names.add(selected_name)

        for candidate_index in ranked_indices:

            if candidate_index == index:
                continue

            score = float(similarity_scores[candidate_index])

            if score <= 0:
                continue

            course = self.courses[candidate_index]

            normalized_name = normalize_name(course["name"])

            if normalized_name in seen_names:
                continue

            seen_names.add(normalized_name)

            recommendations.append({
                "course_id": course["course_id"],
                "name": course["name"],
                "similarity": round(score, 4)
            })

            if len(recommendations) == top_k:
                break

        return recommendations



def main():

    parser = argparse.ArgumentParser(
        description="Recommend similar educational courses"
    )

    parser.add_argument(
        "--course-id",
        default="C_584313"
    )

    parser.add_argument(
        "--top-k",
        type=int,
        default=5
    )

    parser.add_argument(
        "--data",
        type=Path,
        default=DATA_PATH
    )

    args = parser.parse_args()

    model = ContentBasedRecommender(args.data)

    print("Loaded courses:", len(model.courses))
    print("TF-IDF matrix shape:", model.course_vectors.shape)

    if args.course_id not in model.course_index:
        parser.error(f"Unknown course ID: {args.course_id}")

    selected_course = model.courses[
        model.course_index[args.course_id]
    ]

    print("\nSELECTED COURSE")
    print(selected_course["name"])

    recommendations = model.recommend(
        args.course_id,
        args.top_k
    )

    print("\nRECOMMENDATIONS")

    for rank, course in enumerate(recommendations, start=1):

        print(
            f"{rank}. {course['name']} "
            f"| ID: {course['course_id']} "
            f"| Similarity: {course['similarity']:.4f}"
        )


if __name__ == "__main__":
    main()