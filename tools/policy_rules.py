"""
Insurance desk employee checks quick cheat-sheet:
Maternity? → 24 months waiting
Knee surgery? → Need doctor proof
Other? → Ask senior officer
Same idea.
"""
def check_eligibility(query):
    if "maternity" in query.lower():
        return "Covered after 24 months waiting period"
    elif "knee surgery" in query.lower():
        return "Covered if medically necessary"
    return "Need manual verification"