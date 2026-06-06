from pathlib import Path
import os

import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "ai_job_postings_sample.csv"
VISUALS_DIR = BASE_DIR / "visuals"
MPL_CONFIG_DIR = BASE_DIR / ".matplotlib"
MPL_CONFIG_DIR.mkdir(exist_ok=True)
os.environ.setdefault("MPLCONFIGDIR", str(MPL_CONFIG_DIR))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROLE_CATEGORY_MAP = {
    "AI Engineer": "AI/ML",
    "Machine Learning Engineer": "AI/ML",
    "Data Scientist": "AI/ML",
    "Generative AI Intern": "AI/ML",
    "ML Intern": "AI/ML",
    "Data Analyst": "Analyst",
    "Business Analyst": "Analyst",
    "Product Analyst": "Analyst",
    "Python Developer": "Developer",
}


def load_data(path=DATA_PATH):
    """Load sample job posting data."""
    return pd.read_csv(path)


def clean_data(df):
    """Clean basic text fields and add derived analysis columns."""
    cleaned = df.copy()
    text_columns = [
        "job_title",
        "company",
        "location",
        "work_mode",
        "experience_required",
        "employment_type",
        "skills_mentioned",
        "job_portal",
    ]

    for column in text_columns:
        cleaned[column] = cleaned[column].astype(str).str.strip()

    cleaned["salary_lpa"] = pd.to_numeric(cleaned["salary_lpa"], errors="coerce")
    cleaned["posted_date"] = pd.to_datetime(cleaned["posted_date"], errors="coerce")
    cleaned["role_category"] = cleaned["job_title"].map(ROLE_CATEGORY_MAP).fillna("Other")
    cleaned["is_fresher_friendly"] = cleaned["experience_required"].str.contains(
        "0|Fresher|Intern", case=False, na=False
    )
    return cleaned


def split_skills(skills_series):
    skills = []
    for skill_text in skills_series.dropna():
        skills.extend([skill.strip() for skill in skill_text.split(",") if skill.strip()])
    return pd.Series(skills, name="skill")


def save_bar_chart(series, title, xlabel, ylabel, filename, rotation=30):
    plt.figure(figsize=(10, 6))
    series.plot(kind="bar", color="#2563eb")
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=rotation, ha="right")
    plt.tight_layout()
    plt.savefig(VISUALS_DIR / filename)
    plt.close()


def save_work_mode_chart(series):
    plt.figure(figsize=(8, 6))
    series.plot(kind="pie", autopct="%1.1f%%", startangle=90)
    plt.title("Work Mode Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(VISUALS_DIR / "work_mode_distribution.png")
    plt.close()


def generate_visuals(df):
    VISUALS_DIR.mkdir(exist_ok=True)

    save_bar_chart(
        df["job_title"].value_counts(),
        "Top Job Roles",
        "Job Role",
        "Number of Postings",
        "top_job_roles.png",
    )
    save_bar_chart(
        df["location"].value_counts(),
        "Top Job Locations",
        "Location",
        "Number of Postings",
        "top_locations.png",
    )
    save_work_mode_chart(df["work_mode"].value_counts())

    top_skills = split_skills(df["skills_mentioned"]).value_counts().head(10)
    save_bar_chart(
        top_skills,
        "Top 10 Skills",
        "Skill",
        "Mentions",
        "top_10_skills.png",
    )

    avg_salary = df.groupby("job_title")["salary_lpa"].mean().sort_values(ascending=False)
    save_bar_chart(
        avg_salary,
        "Average Salary by Role",
        "Job Role",
        "Average Salary (LPA)",
        "average_salary_by_role.png",
    )

    fresher_roles = (
        df[df["is_fresher_friendly"]]["job_title"].value_counts().sort_values(ascending=False)
    )
    save_bar_chart(
        fresher_roles,
        "Fresher-Friendly Roles",
        "Job Role",
        "Number of Postings",
        "fresher_friendly_roles.png",
    )


def print_summary(df):
    missing_values = df.isna().sum()
    top_roles = df["job_title"].value_counts().head(5)
    top_locations = df["location"].value_counts().head(5)
    top_skills = split_skills(df["skills_mentioned"]).value_counts().head(10)
    avg_salary = df.groupby("job_title")["salary_lpa"].mean().sort_values(ascending=False)
    role_comparison = df.groupby("role_category").agg(
        postings=("job_id", "count"),
        average_salary_lpa=("salary_lpa", "mean"),
        fresher_friendly_jobs=("is_fresher_friendly", "sum"),
    )

    print("\nAI Job Market Analysis - Sample Dataset")
    print("=" * 50)
    print(f"Total postings analyzed: {len(df)}")

    print("\nMissing value check:")
    print(missing_values)

    print("\nTop job roles:")
    print(top_roles)

    print("\nTop locations:")
    print(top_locations)

    print("\nTop 10 skills:")
    print(top_skills)

    print("\nAverage salary by role:")
    print(avg_salary.round(2))

    print("\nAI/ML vs Analyst vs Developer comparison:")
    print(role_comparison.round(2))

    fresher_count = int(df["is_fresher_friendly"].sum())
    print(f"\nFresher-friendly postings: {fresher_count}")

    print("\nBusiness insights:")
    print("- Python and SQL are core skills across AI, data, and analyst roles.")
    print("- Bengaluru and Hyderabad show strong demand in this sample dataset.")
    print("- Analyst and intern roles are more accessible for freshers.")
    print("- GenAI skills such as OpenAI API, LangChain, RAG, and FastAPI are visible in newer roles.")
    print("- Hybrid and remote work modes are common in AI/data job postings.")


def main():
    df = load_data()
    df = clean_data(df)
    print_summary(df)
    generate_visuals(df)
    print(f"\nCharts saved to: {VISUALS_DIR}")


if __name__ == "__main__":
    main()
