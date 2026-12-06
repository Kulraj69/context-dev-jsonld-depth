import jsonld_depth as j

def test_depth():
    assert j.depth({}) == 1 and j.depth("x") == 0
    assert j.depth({"a": [{"b": 1}]}) == 3

def test_blocks():
    html = '<script type="application/ld+json">{"@graph":[{"a":{"b":1}}]}</script><script type="application/ld+json">bad</script>'
    b = j.blocks(html)
    assert len(b) == 1 and j.depth(b[0]) == 4
