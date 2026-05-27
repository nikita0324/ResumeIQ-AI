from skills import skills_list

def extract_skills(text):

    found_skills = []

    text = text.lower()

    for skill in skills_list:

        if skill.lower() in text:
            found_skills.append(skill)

    return found_skills


def calculate_ats_score(skills):

    total_skills = len(skills_list)

    detected = len(skills)

    score = int((detected / total_skills) * 100)

    return score


def get_resume_suggestions(score):

    suggestions = []

    if score < 30:

        suggestions.append("Add more technical skills.")
        suggestions.append("Improve resume formatting.")
        suggestions.append("Include projects and internships.")

    elif score < 60:

        suggestions.append("Add more relevant keywords.")
        suggestions.append("Mention certifications.")
        suggestions.append("Improve project descriptions.")

    else:

        suggestions.append("Your resume looks strong.")
        suggestions.append("Try adding measurable achievements.")
        suggestions.append("Keep updating your skills.")

    return suggestions