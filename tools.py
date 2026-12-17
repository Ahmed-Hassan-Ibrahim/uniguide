from rag.retrieval import search_documents


def calculate_gpa(courses):
    if not courses:
        return "Please provide at least one course."

    total_points = 0.0
    total_credits = 0.0

    for course in courses:
        grade = float(course["grade_points"])
        credits = float(course["credits"])

        if not 0 <= grade <= 4:
            return "Grade points must be between 0 and 4 for this sample GPA scale."
        if credits <= 0:
            return "Course credits must be greater than zero."

        total_points += grade * credits
        total_credits += credits

    gpa = total_points / total_credits
    return f"Calculated GPA: {gpa:.2f} / 4.00 (total attempted credits: {total_credits:g})."


def search_university_docs(query):
    results = search_documents(query, top_k=3)
    if not results:
        return "No relevant information was found in the uploaded university document."

    output = ["Relevant information retrieved from the university document:"]
    for number, item in enumerate(results, start=1):
        output.append(
            f"{number}. {item['text']}\n"
            f"Source: {item['source']} | Section: {item['section']} "
            f"| Similarity: {item['score']:.3f}"
        )
    return "\n\n".join(output)


def run_tool(name, arguments):
    if name == "calculate_gpa":
        return calculate_gpa(arguments["courses"])
    if name == "search_university_docs":
        return search_university_docs(arguments["query"])
    return f"Unknown tool: {name}"