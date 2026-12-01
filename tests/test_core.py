from tiangang_hu.core import load, refine, pour


def test_refine_removes_impurity():
    load([1, 2, 3, 4])
    refine([lambda m: m % 2 == 0])
    out = pour()
    assert out["material"] == [2, 4]
    assert out["history"][0]["removed"] == 2


def test_empty_hu_rejected():
    assert not refine([])["ok"]
