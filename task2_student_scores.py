
import requests
import pandas as pd
import matplotlib.pyplot as plt

API_URL = "https://jsonplaceholder.typicode.com/users"


def fetch_student_data():
    try:
        response = requests.get(API_URL, timeout=15)
        response.raise_for_status()

        users = response.json()

        # Demonstration dataset:
        # JSONPlaceholder provides user details, not test scores.
        students = []

        for index, user in enumerate(users):
            students.append({
                "name": user["name"],
                "score": [85, 90, 78, 92, 88, 76, 95, 81, 89, 84][index]
            })

        return students

    except requests.RequestException as error:
        print("API Error:", error)
        return []


def process_data(students):
    if not students:
        print("No student data available.")
        return None

    df = pd.DataFrame(students)

    average_score = df["score"].mean()

    print("\nStudent Scores:")
    print(df.to_string(index=False))

    print(f"\nAverage Score: {average_score:.2f}")

    return df


def create_chart(df):
    if df is None:
        return

    plt.figure(figsize=(10, 5))

    plt.bar(df["name"], df["score"])

    plt.title("Student Test Scores")
    plt.xlabel("Students")
    plt.ylabel("Test Scores")

    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()

    plt.savefig("student_scores.png")
    plt.show()


def main():
    students = fetch_student_data()

    df = process_data(students)

    create_chart(df)


if __name__ == "__main__":
    main()
