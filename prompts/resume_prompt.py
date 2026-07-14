def resume_summary_prompt(job_description: str):

    return f"""
            You're a resume assistant. Read the following job description and summarize the key qualifications and experience the ideal candidate should have, phrased as if from the 
                        perspective of a strong applicant's resume summary.

            Job description: {job_description}
            """