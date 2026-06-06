DROP TABLE IF EXISTS job_postings;

CREATE TABLE job_postings (
    job_id INTEGER PRIMARY KEY,
    job_title VARCHAR(100),
    company VARCHAR(100),
    location VARCHAR(50),
    work_mode VARCHAR(20),
    experience_required VARCHAR(50),
    employment_type VARCHAR(30),
    salary_lpa DECIMAL(5, 2),
    skills_mentioned TEXT,
    job_portal VARCHAR(50),
    posted_date DATE,
    application_link TEXT
);
