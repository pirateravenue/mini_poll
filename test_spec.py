
# test_spec.py
from solution_v0 import create_poll, vote, poll_results

def test_create_poll():
    poll = create_poll("Favori renk?", ["Kırmızı", "Mavi"])
    assert poll["question"] == "Favori renk?"
    assert poll["votes"] == [0, 0]

def test_vote_and_results():
    poll = create_poll("Favori meyve?", ["Elma", "Muz"])
    vote(poll, 0)
    vote(poll, 1)
    vote(poll, 0)
    results = poll_results(poll)
    assert results == ["Elma: 2 oy", "Muz: 1 oy"]
def test_winner():
    poll = create_poll("Favori?", ["A", "B"])
    vote(poll, 0)
    vote(poll, 0)
    vote(poll, 1)
    assert get_winner(poll) == "A"  
def test_percentages():
    poll = create_poll("Test", ["A", "B"])
    vote(poll, 0)
    vote(poll, 0)
    vote(poll, 1)
    assert poll_percentages(poll) == [66.67, 33.33]

# Testleri çalıştır
test_create_poll()
test_vote_and_results()
test_winner()
test_percentages()
print("Tüm testler geçti!")
