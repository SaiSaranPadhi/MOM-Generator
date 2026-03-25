import requests

def generate_mom(transcript):
    prompt = f"""
You are an expert meeting assistant.

Convert the following transcript into structured Minutes of Meeting.

Transcript:
{transcript}

Output format:

1. Meeting Title:
2. Key Discussion Points:
3. Decisions Made:
4. Action Items:
5. Summary:
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]