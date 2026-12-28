import json
import re

STOP_WORDS = {"weather", "mausam", "barish", "rain", "temperature",
              "ka", "ki", "k", "ke", "mein", "me", "kya", "hai", "ha",
              "batao", "kesa", "kaisa", "what", "is", "the", "of", "in"}


def clean_expression(expr):
    """Turn '25% of 800' into '25/100*800' and drop words."""
    expr = str(expr).lower()
    expr = expr.replace("% of", "/100*").replace("%", "/100*")
    expr = expr.replace("ki power", "**").replace("power", "**")
    expr = expr.replace("plus", "+").replace("jama", "+")
    expr = expr.replace("minus", "-").replace("manfi", "-")
    expr = expr.replace("multiply", "*").replace("times", "*").replace("zarab", "*")
    expr = expr.replace("divide", "/").replace("taqseem", "/")
    expr = re.sub(r"[^0-9+\-*/.() ]", " ", expr)
    return re.sub(r"\s+", "", expr)


def _fallback(user_query):
    """Simple rule used only when model output cannot be trusted."""
    if re.search(r"\d", user_query):
        return {"thought": "Digits are present, so the calculator should be used.",
                "action": "calculator",
                "input": clean_expression(user_query),
                "fallback_used": True}
    words = [w for w in re.findall(r"[a-zA-Z]+", user_query)
             if w.lower() not in STOP_WORDS]
    return {"thought": "It is text, so the weather tool should be used.",
            "action": "weather",
            "input": " ".join(words).title(),
            "fallback_used": True}


def parse_llm_response(text, user_query):
    """Extract {thought, action, input} from the model reply."""
    try:
        match = re.search(r"\{.*\}", text or "", re.DOTALL)
        data = json.loads(match.group())
        action = str(data.get("action", "")).lower().strip()
        tool_input = str(data.get("input", "")).strip()
        thought = str(data.get("thought", "")).strip()

        # Unknown tool name or empty input: do not dispatch, use fallback.
        if action not in ("weather", "calculator") or not tool_input:
            return _fallback(user_query)

        # Sanity check: calculator chosen but the query has no number,
        # so the model invented the numbers itself.
        if action == "calculator" and not re.search(r"\d", user_query):
            return _fallback(user_query)

        if action == "calculator":
            tool_input = clean_expression(tool_input) or clean_expression(user_query)

        # Thought must be a reason, not an invented result.
        if not thought or len(thought) > 90 or "°" in thought:
            thought = ("It is a weather question, so the weather tool should be used."
                       if action == "weather"
                       else "It is a math question, so the calculator tool should be used.")

        return {"thought": thought, "action": action,
                "input": tool_input, "fallback_used": False}
    except Exception:
        return _fallback(user_query)
