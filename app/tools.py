import json
from pathlib import Path
from typing import Any, Dict, List, Optional

# Locate bank_knowledge.json relative to this file
KNOWLEDGE_BASE_PATH = Path(__file__).parent.parent / "bank_knowledge.json"

def _load_knowledge_base() -> Dict[str, List[Dict[str, Any]]]:
    """Loads the banking knowledge base JSON file from disk."""
    if not KNOWLEDGE_BASE_PATH.exists():
        return {}
    with open(KNOWLEDGE_BASE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def search_bank_knowledge(query: str, topic: Optional[str] = None) -> dict:
    """Searches the Credit One Bank knowledge base for information on banking products, accounts, loans, transfers, and FAQs.

    Args:
        query: The search keywords or question to look up (e.g., 'credit card rewards', 'report fraud', 'APY rate', 'wire transfer').
        topic: Optional category to filter by. Valid topics are: 'credit_cards', 'checking_savings', 'loans_mortgages', 'transfers_payments', 'security_faqs'.

    Returns:
        A dictionary containing matching banking knowledge items up to a maximum limit to prevent token bloat.
    """
    kb_data = _load_knowledge_base()
    if not kb_data:
        return {"status": "error", "message": "Knowledge base file not found or empty."}

    query_lower = query.lower().strip()
    query_terms = [term for term in query_lower.split() if len(term) > 1]

    topics_to_search = [topic] if topic and topic in kb_data else list(kb_data.keys())
    matched_results: List[Dict[str, Any]] = []

    for t in topics_to_search:
        items = kb_data.get(t, [])
        for item in items:
            # Prepare searchable text from all fields
            title_text = str(item.get("title", "")).lower()
            details_text = str(item.get("details", "")).lower()
            eligibility_text = str(item.get("eligibility", "")).lower()
            rates_text = str(item.get("rates", "")).lower()
            tags = [str(tag).lower() for tag in item.get("tags", [])]
            tags_text = " ".join(tags)

            combined_text = f"{title_text} {details_text} {eligibility_text} {rates_text} {tags_text}"

            # Check matching score based on term hits or substring match
            score = 0
            if query_lower in title_text or query_lower in details_text:
                score += 5
            for term in query_terms:
                if term in title_text:
                    score += 3
                if term in tags:
                    score += 2
                if term in combined_text:
                    score += 1

            if score > 0 or not query_terms:
                result_entry = {
                    "topic": t,
                    "item_id": item.get("item_id"),
                    "title": item.get("title"),
                    "details": item.get("details"),
                    "eligibility": item.get("eligibility"),
                    "rates": item.get("rates"),
                    "relevance_score": score,
                }
                matched_results.append(result_entry)

    # Sort by relevance score descending and cap at top 4 results
    matched_results.sort(key=lambda x: x.get("relevance_score", 0), reverse=True)
    top_results = matched_results[:4]

    if not top_results:
        return {
            "status": "no_results_found",
            "message": f"No banking items matched the query '{query}'. Try broader terms or check topic names.",
            "available_topics": list(kb_data.keys()),
        }

    # Remove relevance_score from final output cleanly
    for res in top_results:
        res.pop("relevance_score", None)

    return {
        "status": "success",
        "result_count": len(top_results),
        "results": top_results,
    }
