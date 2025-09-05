from dotenv import load_dotenv
load_dotenv()

from textwrap import dedent
from crewai import Agent, Crew

from tasks import MatcherTasks
from agents import MatcherAgents

tasks = MatcherTasks()
agents = MatcherAgents()

print("## Welcome to the Job Matcher Crew")
print('-------------------------------')
path_to_jobs_csv = 'jobs.csv'
path_to_cv = 'cv.md'

# Create Agents
cv_reader_agent = agents.cv_reader_agent()
job_matcher_agent = agents.matcher_agent()
# creative_agent = agents.creative_content_creator_agent()
# Create Tasks
cv_read = tasks.cv_reader_task(cv_reader_agent, path_to_cv)
job_match = tasks.matcher_task(job_matcher_agent, path_to_jobs_csv, path_to_cv)
# campaign_development = tasks.campaign_development(strategy_planner_agent, product_website, product_details)

# Create Crew responsible for Copy
matcher_crew = Crew(
	agents=[
		cv_reader_agent,
		job_matcher_agent,
	],
	tasks=[
		cv_read,
		job_match,
	],
	verbose=True
)

image = matcher_crew.kickoff()


# Print results
print("\n\n########################")
print("## Here is the result")
print("########################\n")
print("Your post copy:")
# print(ad_copy)
print("'\n\nYour midjourney description:")
print(image)