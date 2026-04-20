
# solution_v0.py

def create_poll(question, options):
    """Yeni anket oluşturur"""
    poll = {"question": question, "options": options, "votes": [0]*len(options)}
    return poll

def vote(poll, option_index):
    """Belirli bir seçeneğe oy verir"""
    if 0 <= option_index < len(poll["options"]):
        poll["votes"][option_index] += 1
    return poll

def poll_results(poll):
    """Anket sonuçlarını gösterir"""
    results = []
    for option, votes in zip(poll["options"], poll["votes"]):
        results.append(f"{option}: {votes} oy")
    return results
def get_winner(poll):
    max_votes = max(poll["votes"])
    index = poll["votes"].index(max_votes)
    return poll["options"][index]
   def poll_percentages(poll):
    total_votes = sum(poll["votes"])
    if total_votes == 0:
        return [0]*len(poll["votes"])
    
    percentages = []
    for v in poll["votes"]:
        percentages.append(round((v / total_votes) * 100, 2))
    return percentages
    
