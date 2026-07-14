from pathlib import Path
from graph.workflow import build_graph

app = build_graph()

with open("data/job_description.txt", "r", encoding="utf-8") as file:
    job_description = file.read()

input_state = {"job_description": job_description}

result = app.invoke(input_state)

# Create the output directory if it doesn't exist
output_dir = Path("output")
output_dir.mkdir(exist_ok=True)

# Write the file
output_file = output_dir / "cover_letter_content.txt"

with open("output/cover_letter_content.txt", "w", encoding="utf-8") as f:
    f.write("=== Resume Summary ===\n\n")
    f.write(result["resume_summary"])

    f.write("\n\n")
    f.write("=" * 80)
    f.write("\n\n")

    f.write("=== Cover Letter ===\n\n")
    f.write(result["cover_letter"])

print("Output written to output/cover_letter_content.txt")