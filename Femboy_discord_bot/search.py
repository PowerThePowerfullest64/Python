# from ddgs import DDGS

# def search_web(query: str) -> tuple[str, bool]:
#   """Search the web for current information, news, or live facts.

#   Args:
#       query: The search terms to look up.
#   """
#   print(f"Searching for: {query}")
#   try:
#     results = DDGS().text(query, max_results=3)
#   except Exception as e:
#     print(f"Error in search_web: {e}.")
#     return "No search results were found. Try adjusting your search query.", False
#   if not results:
#     return "No search results were found. Try adjusting your search query.", False

#   return "\n\n".join(
#       f"Title: {r['title']}\nURL: {r['href']}\nSnippet: {r['body']}"
#       for r in results
#   ), True

# if __name__ == "__main__":
#     print(search_web("Charlie Kirk"))

import time
from ddgs import DDGS

search_cache: dict[str, str] = {}
last_search_time = 0.0


def search_web(query: str) -> tuple[str, bool]:
  """Search the web for live facts, news, or current information.

  Args:
      query: Short search keywords ONLY (2 to 5 words). Never pass full
        sentences.
  """
  global last_search_time
  clean_query = query.strip().lower()

  # Return cached results immediately if the same query was already searched
  if clean_query in search_cache:
    return search_cache[clean_query], True

  # Enforce a short cooldown between live searches to reduce rate-limit blocks
  elapsed = time.time() - last_search_time
  if elapsed < 3.0:
    time.sleep(3.0 - elapsed)

  try:
    last_search_time = time.time()
    # backend="auto" lets ddgs pick working engines automatically
    results = DDGS(timeout=15).text(
        query,
        max_results=5,
        backend="auto",
    )
  except Exception as e:
    return (
        f"Search temporarily unavailable ({e}). Answer from your own knowledge"
        " if possible."
    ), True

  if not results:
    return f"No results found for '{query}'. Try 2-4 simpler keywords."

  formatted = "\n\n---\n\n".join(
      f"Title: {r.get('title', '')}\nURL: {r.get('href', '')}\nSnippet:"
      f" {r.get('body', '')}"
      for r in results[:4]
  )

  search_cache[clean_query] = formatted
  return formatted, True