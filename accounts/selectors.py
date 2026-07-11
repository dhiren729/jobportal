from .models import CandidateProfile


def get_profile_completion(user):

    profile = user.candidate_profile

    completed = 0
    total = 7

    if profile.phone:
        completed += 1

    if profile.address:
        completed += 1

    if profile.bio:
        completed += 1

    if profile.education:
        completed += 1

    if profile.experience:
        completed += 1

    if profile.resume:
        completed += 1

    if profile.profile_picture:
        completed += 1

    percentage = int((completed / total) * 100)

    return {
        "profile": profile,
        "completed": completed,
        "total": total,
        "percentage": percentage,
    }