import os
from textwrap import dedent
from crewai import Agent, LLM
from crewai_tools import CSVSearchTool, FileReadTool

from langchain_groq import ChatGroq

class MatcherAgents:
	def __init__(self):
		self.llm = LLM(model="groq/llama-3.3-70b-versatile")

	def cv_reader_agent(self):
		return Agent(
			role="CV Reader",
			goal=dedent("""\
				Extract relevant information from the CV, such as skills, experience, and education."""),
			backstory=dedent("""\
				With years of experience in HR, you excel at quickly identifying key qualifications in resumes."""),
			tools=[
					CSVSearchTool(csv="jobs.csv")
			],
			allow_delegation=False,
			llm=self.llm,
			verbose=True
		)

	def matcher_agent(self):
		return Agent(
			role="Job Opportunities Parser",
			goal=dedent("""\
				Extract job descriptions from the CSV file, including job title, required skills, and responsibilities."""),
			backstory=dedent("""\
				A data analyst who has transitioned into HR, you have a knack for organizing and interpreting job data."""),
			tools=[
					FileReadTool(file_path="cv.md")
			],
			llm=self.llm,
			verbose=True
		)

	# def creative_content_creator_agent(self):
	# 	return Agent(
	# 		role="Creative Content Creator",
	# 		goal=dedent("""\
	# 			Develop compelling and innovative content
	# 			for social media campaigns, with a focus on creating
	# 			high-impact Instagram ad copies."""),
	# 		backstory=dedent("""\
	# 			As a Creative Content Creator at a top-tier
	# 			digital marketing agency, you excel in crafting narratives
	# 			that resonate with audiences on social media.
	# 			Your expertise lies in turning marketing strategies
	# 			into engaging stories and visual content that capture
	# 			attention and inspire action."""),
	# 		tools=[
	# 				BrowserTools.scrape_and_summarize_website,
	# 				SearchTools.search_internet,
	# 				SearchTools.search_instagram
	# 		],
	# 		llm=self.llm,
	# 		verbose=True
	# 	)
