from django.core.exceptions import ValidationError


def validate_resume(file):

    allowed = [
        ".pdf",
        ".doc",
        ".docx",
    ]

    filename = file.name.lower()

    if not any(
        filename.endswith(ext)
        for ext in allowed
    ):
        raise ValidationError(
            "Only PDF, DOC and DOCX files are allowed."
        )

    if file.size > 5 * 1024 * 1024:
        raise ValidationError(
            "Maximum file size is 5 MB."
        )