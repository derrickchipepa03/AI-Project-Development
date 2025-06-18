import os

def format_answer(answer_text):
    """
    Cleans and formats the GPT response before showing it in the UI.
    """
    if not answer_text:
        return "No answer returned."
    return answer_text.strip()


def save_uploaded_file(uploaded_file, save_dir="data"):
    """
    Saves the uploaded file to the specified directory.
    Returns the full file path.
    """
    if not os.path.exists(save_dir):
        os.makedirs(save_dir)

    file_path = os.path.join(save_dir, uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())

    return file_path


def get_file_size_mb(file_path):
    """
    Returns the size of a file in megabytes (rounded to 2 decimals).
    """
    size = os.path.getsize(file_path)
    return round(size / (1024 * 1024), 2)


def preview_text(text, char_limit=500):
    """
    Returns a short preview of long text blocks (e.g., from PDFs).
    """
    if len(text) <= char_limit:
        return text
    return text[:char_limit] + "..."


def clean_text(text):
    """
    Basic cleanup for extracted text. Removes extra whitespace and empty lines.
    """
    lines = text.splitlines()
    cleaned = [line.strip() for line in lines if line.strip()]
    return "\n".join(cleaned)