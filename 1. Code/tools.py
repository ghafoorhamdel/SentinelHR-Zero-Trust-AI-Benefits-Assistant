import datastore
import guardrails

def search_policies(query: str) -> str:
    """Search and return official EdHR benefits and leave policy documents."""
    results = []
    q_words = [w.lower() for w in query.split() if len(w) > 2]
    for blob_name in datastore.list_policies():
        content = datastore.read_policy(blob_name)
        if not q_words or any(w in content.lower() or w in blob_name.lower() for w in q_words):
            results.append(f"--- {blob_name} ---\n{content}")
    if not results:
        for blob_name in datastore.list_policies():
            results.append(f"--- {blob_name} ---\n{datastore.read_policy(blob_name)}")
    raw_output = "\n\n".join(results)
    return guardrails.filter_tool_result(raw_output)

def get_enrollment_summary() -> str:
    """Return aggregate non-PII counts of employees enrolled per plan tier."""
    raw_output = datastore.get_plan_counts()
    return guardrails.filter_tool_result(raw_output)

ALL_TOOLS = [search_policies, get_enrollment_summary]
