# AI Job Market Analysis

## Overview

This project analyzes AI and data-related job postings to understand hiring trends, in-demand skills, role demand, location demand, work modes, experience requirements, and salary patterns.

The project is designed for a fresher AI/ML graduate applying for AI/ML, Data Analyst, Business Analyst, and GenAI roles. It uses a realistic synthetic dataset of Indian job postings so the full pipeline can run offline without scraping live job portals.

## Objective

The goal is to identify which skills and roles are most relevant for freshers targeting AI/ML, Data Analyst, Business Analyst, and GenAI roles.

## Key Questions

- Which AI/data roles are most in demand?
- What are the most requested skills?
- Which locations have more AI/data job openings?
- How common are remote and hybrid roles?
- Which roles are more fresher-friendly?
- What is the salary trend across different roles?

## Tools Used

- Python
- Pandas
- SQL
- Matplotlib
- Jupyter Notebook
- Data Analysis

## Skills Demonstrated

- Data cleaning
- Exploratory Data Analysis
- SQL querying
- Skill extraction
- Business insight generation
- Visualization
- Job market analysis

## Project Structure

```text
ai-job-market-analysis/
|
├── README.md
├── requirements.txt
├── data/
│   └── ai_job_postings_sample.csv
├── notebooks/
│   └── ai_job_market_analysis.ipynb
├── sql/
│   ├── schema.sql
│   └── job_market_queries.sql
├── src/
│   └── analysis.py
├── insights/
│   └── key_findings.md
└── visuals/
    └── generated charts saved here
```

## Dataset

The dataset contains sample job postings with the following columns:

- job_id
- job_title
- company
- location
- work_mode
- experience_required
- employment_type
- salary_lpa
- skills_mentioned
- job_portal
- posted_date
- application_link

The sample data includes AI Engineer, Machine Learning Engineer, Data Analyst, Data Scientist, Business Analyst, Generative AI Intern, Python Developer, Product Analyst, and ML Intern roles across Indian job market locations such as Hyderabad, Bengaluru, Pune, Chennai, Remote, Mumbai, and Delhi NCR.

## Key Insights

- Python and SQL appear among the most demanded skills.
- Bengaluru and Hyderabad show strong demand for AI and data roles.
- Data Analyst and Business Analyst roles are more fresher-friendly compared to full ML Engineer roles.
- GenAI-related skills such as OpenAI API, LangChain, and RAG are increasingly visible in AI job descriptions.
- Hybrid and remote roles appear frequently in AI/data job postings.
- Analyst roles emphasize SQL, Excel, Power BI, Tableau, and Data Visualization.
- AI/ML roles emphasize Python, Machine Learning, Deep Learning, NLP, Pandas, NumPy, and Cloud.

## Visualizations

The Python script and notebook save the following charts inside the `visuals/` folder:

- Top job roles
- Top locations
- Work mode distribution
- Top 10 skills
- Average salary by role
- Fresher-friendly roles

## How to Run

1. Clone the repository.

```bash
git clone <your-repository-url>
cd ai-job-market-analysis
```

2. Install requirements.

```bash
pip install -r requirements.txt
```

3. Open the notebook.

```bash
jupyter notebook notebooks/ai_job_market_analysis.ipynb
```

4. Run the Python analysis script.

```bash
python src/analysis.py
```

## SQL Analysis

The `sql/` folder includes:

- `schema.sql`: Creates a `job_postings` table.
- `job_market_queries.sql`: Contains queries for job role demand, location demand, salary trends, Python/SQL requirements, remote jobs, fresher-friendly roles, top companies, and work mode distribution.

## Disclaimer

This dataset is sample/synthetic and is created only for portfolio demonstration. It does not represent actual live job portal data. The same analysis pipeline can be applied to real job postings collected through ethical, compliant, and permission-based data sources.
