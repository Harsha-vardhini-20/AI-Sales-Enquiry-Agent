
import json
import urllib.request
import urllib.error


def generate_sales_assistance(customer_name, enquiry):

    prompt = f"""
    You are a helpful shop sales assistant.

    Customer name: {customer_name}
    Customer request: {enquiry}

    SUMMARY:
    Summarize what the customer wants in one sentence.

    SUGGESTED REPLY:
    Write a friendly and professional reply asking about their requirements.

    Do not invent prices or availability.
    """

    payload = {
        "model": "llama3.2:1b",
        "prompt": prompt,
        "stream": False
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))

        ai_text = result.get("response", "")

        enquiry_lower = enquiry.lower()

        # Enquiry category classification
        category = "Other"

        if any(word in enquiry_lower for word in ["laptop", "computer"]):
            category = "Electronics"
        elif any(word in enquiry_lower for word in ["chair", "table", "desk"]):
            category = "Furniture"
        elif any(word in enquiry_lower for word in ["printer", "scanner"]):
            category = "Office Equipment"
        elif any(word in enquiry_lower for word in ["keyboard", "mouse"]):
            category = "Computer Accessories"

        # Enquiry priority classification
        if any(word in enquiry_lower for word in ["urgent", "asap", "immediately"]):
            priority = "High"
        elif any(word in enquiry_lower for word in ["quote", "quotation", "price"]):
            priority = "Medium"
        else:
            priority = "Low"

        return (
            f"{ai_text}\n\n"
            f"CATEGORY:\n{category}\n\n"
            f"PRIORITY:\n{priority}"
        )

    except urllib.error.URLError as error:
        raise RuntimeError(
            "Could not connect to Ollama. Check whether Ollama is running."
        ) from error

    except TimeoutError as error:
        raise RuntimeError(
            "Ollama took too long to respond."
        ) from error
