def cover_letter_prompt(summary: str):

    return f"""
    You're a cover letter writing assistant. Using the resume summary below, write a professional and personalized cover letter for the following job.

        Resume summary: {summary}
    """