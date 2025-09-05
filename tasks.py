from crewai import Task
from textwrap import dedent

class MatcherTasks:
	def cv_reader_task(self, agent, path_to_cv):
		return Task(description=dedent(f"""\
			    Extract relevant information from the given CV. Focus on skills, experience,
                education, and key achievements.
                Ensure to capture the candidate's professional summary, technical skills,
                work history, and educational background.


                CV file: {path_to_cv}
			""",),
            expected_output = dedent("""\
            A structured summary of the CV, including:
            - Professional Summary
            - Technical Skills
            - Work History
            - Education
            - Key Achievements
                """,),
			agent=agent
		)

	def matcher_task(self, agent, path_to_jobs_csv, path_to_cv):
		return Task(description=dedent(f"""\
                Match the CV to the job opportunities based on skills, experience, and key
                achievements.
                Evaluate how well the candidate's profile fits each job description,
                focusing on the alignment of skills, work history, and key achievements
                with the job requirements.


                Jobs CSV file: {path_to_jobs_csv}

                CV file: {path_to_cv}
			"""),
            expected_output= dedent("""\
                A ranked list of job opportunities that best match the CV, including:
                - Job Title
                - Match Score (based on skills and experience)
                - Key Matching Points
                """,),
			agent=agent
		)

	def campaign_development(self, agent, product_website, product_details):
		return Task(description=dedent(f"""\
			You're creating a targeted marketing campaign for: {product_website}.
			Extra details provided by the customer: {product_details}.

			To start this campaing we will need a strategy and creative content ideas.
			It should be meticulously designed to captivate and engage
			the product's target audience.

			Based on your ideas your co-workers will create the content for the campaign.

			Your final answer MUST be ideas that will resonate with the audience and
			also include ALL context you have about the product and the customer.
			"""),
			agent=agent
		)
