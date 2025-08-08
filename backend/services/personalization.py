

from utils.prompt_templates import content_prompt

def recommend_content(user_id):
    #Mock profile
    profile = {"level":"beginner", "interests":["AI",""]}
    prompt = content_prompt.format(profile=profile)
    return{"user_id":user_id, "recommend":["Intro to AI","Python Basics"]}