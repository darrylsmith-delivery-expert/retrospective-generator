import csv
from collections import Counter

def generate_insights(filename):
    """Generate basic keyword frequency from a JIRA export CSV"""
    with open(filename, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        comments = " ".join(row["Summary"].lower() for row in reader)
    keywords = [word for word in comments.split() if len(word) > 4]
    freq = Counter(keywords)
    return freq.most_common(5)

print("Top patterns from sprint:", generate_insights("sample_jira_export.csv"))
