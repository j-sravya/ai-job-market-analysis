-- 1. Count jobs by title
SELECT job_title, COUNT(*) AS job_count
FROM job_postings
GROUP BY job_title
ORDER BY job_count DESC;

-- 2. Count jobs by location
SELECT location, COUNT(*) AS job_count
FROM job_postings
GROUP BY location
ORDER BY job_count DESC;

-- 3. Average salary by role
SELECT job_title, ROUND(AVG(salary_lpa), 2) AS average_salary_lpa
FROM job_postings
GROUP BY job_title
ORDER BY average_salary_lpa DESC;

-- 4. Jobs requiring Python
SELECT job_id, job_title, company, location, salary_lpa
FROM job_postings
WHERE skills_mentioned LIKE '%Python%';

-- 5. Jobs requiring SQL
SELECT job_id, job_title, company, location, salary_lpa
FROM job_postings
WHERE skills_mentioned LIKE '%SQL%';

-- 6. Remote jobs count
SELECT COUNT(*) AS remote_jobs
FROM job_postings
WHERE work_mode = 'Remote' OR location = 'Remote';

-- 7. Fresher-friendly jobs
SELECT job_id, job_title, company, location, experience_required, salary_lpa
FROM job_postings
WHERE experience_required LIKE '%0%'
   OR experience_required LIKE '%Fresher%'
   OR experience_required LIKE '%Intern%';

-- 8. Top companies hiring
SELECT company, COUNT(*) AS openings
FROM job_postings
GROUP BY company
ORDER BY openings DESC
LIMIT 10;

-- 9. Work mode distribution
SELECT work_mode, COUNT(*) AS job_count
FROM job_postings
GROUP BY work_mode
ORDER BY job_count DESC;

-- 10. Role-wise average salary
SELECT
    CASE
        WHEN job_title IN ('AI Engineer', 'Machine Learning Engineer', 'Data Scientist', 'Generative AI Intern', 'ML Intern')
            THEN 'AI/ML'
        WHEN job_title IN ('Data Analyst', 'Business Analyst', 'Product Analyst')
            THEN 'Analyst'
        WHEN job_title = 'Python Developer'
            THEN 'Developer'
        ELSE 'Other'
    END AS role_category,
    COUNT(*) AS job_count,
    ROUND(AVG(salary_lpa), 2) AS average_salary_lpa
FROM job_postings
GROUP BY role_category
ORDER BY average_salary_lpa DESC;
