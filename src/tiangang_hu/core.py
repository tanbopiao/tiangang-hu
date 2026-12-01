"""天罡壶核心算子：淬炼熔炉。铭文：天罡炼物，粗进精出。"""
from __future__ import annotations
from typing import Any, Callable, Dict, List

_HU: Dict[str, Any] = {"material": None, "history": []}


def load(material: Any) -> Dict[str, Any]:
    """投料：粗料入壶，清空旧淬炼史。"""
    _HU["material"] = material
    _HU["history"] = []
    return {"ok": True, "rounds": 0}


def refine(rules: List[Callable[[Any], bool]]) -> Dict[str, Any]:
    """淬炼一轮：按规去杂（不过规的成分剔除），留痕。"""
    mat = _HU["material"]
    if mat is None:
        return {"ok": False, "reason": "empty"}
    if isinstance(mat, list):
        kept = [m for m in mat if all(r(m) for r in rules)]
        removed = len(mat) - len(kept)
    else:
        kept, removed = (mat, 0) if all(r(mat) for r in rules) else (None, 1)
    _HU["material"] = kept
    _HU["history"].append({"removed": removed, "kept": kept if isinstance(kept, int) else len(kept) if isinstance(kept, list) else 1})
    return {"ok": True, "removed": removed, "rounds": len(_HU["history"])}


def pour() -> Dict[str, Any]:
    """出料：精料出壶，附淬炼史；壶清空。"""
    out = {"material": _HU["material"], "history": list(_HU["history"])}
    _HU["material"], _HU["history"] = None, []
    return out


DISPATCH = {"load": load, "refine": refine, "pour": pour}
TOOLS_META = {
    "load": {"desc": "粗料入壶", "schema": {"type": "object", "properties": {"material": {}}}, "required": ["material"]},
    "refine": {"desc": "淬炼一轮（按规去杂，留痕）", "schema": {"type": "object", "properties": {}}},
    "pour": {"desc": "精料出壶（附淬炼史）", "schema": {"type": "object", "properties": {}}},
}
