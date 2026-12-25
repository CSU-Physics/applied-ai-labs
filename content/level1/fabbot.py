"""fabbot: a PRACTICE language model for Lab 5.1.

It is not a real language model. It returns prepared answers, including the kinds of
mistakes real models make, so that everyone gets the same results, for free, with no key
and no data leaving the browser.
"""

_NAMES = ["safety", "vacuum", "temperature", "software", "supplies"]
_GUESS = [("safety", ["smoke", "fire", "spark", "leak", "gas", "burn"]),
          ("supplies", ["order", "out of", "restock", "spare"]),
          ("software", ["screen", "log in", "software", "recipe", "error", "computer"]),
          ("temperature", ["heat", "temperature", "chiller", "cool", "furnace"]),
          ("vacuum", ["pump", "vacuum", "pressure", "gauge"])]


def _guess(text):
    low = text.lower()
    for name, words in _GUESS:
        if any(w in low for w in words):
            return name
    return "safety"


def ask(prompt):
    """Return the practice model's answer to a prompt, as text."""
    low = prompt.lower()
    request = prompt.rsplit("Request:", 1)[-1].strip()
    name = _guess(request)
    n = sum(map(ord, request))
    if not all(c in low for c in _NAMES):
        return ("That sounds like something the maintenance team should look at. "
                "It might be a " + name + " issue, or possibly something mechanical.")
    if n % 11 == 0:
        return "I am not sure. It could be vacuum or temperature."
    if n % 13 == 0:
        return "mechanical"
    if n % 7 == 0:
        return _NAMES[(_NAMES.index(name) + 1) % 5]
    return [name, name.capitalize() + ".", "Category: " + name, "**" + name + "**",
            "I think this is a " + name + " request."][n % 5]
