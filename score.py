def calculate_score(skills:str,interview_rating:int):

    skill_list =skills.split(",")
    skill_count = len(skill_list)

    skill_score = skill_count * 10
    rating_score = interview_rating *10

    total_score = skill_score + rating_score

    if total_score > 100:
        total_score = 100

    return total_score    

