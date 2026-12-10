from model import frames, visited_count
def test_visited():
    assert visited_count(frames()) == 5
    assert visited_count([(0,0),(0,0)]) == 1
