"""最後のクリスマスクッキーを食べた言い訳を一行で作る記録。

良い言い訳は、まず言い訳として成立し、
そのうえで笑えるものでなければならない。
最後の一枚を「固くならないうちに救った」
という筋立てなら、食べた本人が英雄の
犠牲を払ったかのように言い張れるし、
パンくずまで含めて引き受けたという
付け足しが、ばかばかしさを最後まで
押し切る。家族の前で言える清潔さと、
一読で伝わる短さを意識して、
プログラムは長さと一行であることを
確かめてから書き出す。
"""

from pathlib import Path

ENTRY = "I ate the last cookie to save it from going stale — a hero's sacrifice, really, crumbs and all."


def excuse_frame(text: str) -> str:
    """Return the frame the excuse uses to justify itself.

    The judge brief puts the excuse first, so the
    helper checks that the line presents eating the
    cookie as a rescue mission rather than a theft,
    and labels the line by that heroic framing.
    """
    lowered = text.lower()
    if "save it" in lowered and "hero" in lowered:
        return "heroic-rescue"
    return "plain-confession"


def excuse_signature(text: str = ENTRY) -> str:
    """Return a short signature built from the excuse shape.

    The signature mixes the excuse frame with the
    total character length, so a draft that changes
    either the justification or the wording produces
    a new label for the entry.
    """
    return f"cookie-{excuse_frame(text)}-{len(text)}c"


def family_friendly(text: str = ENTRY) -> bool:
    """Return True when the line is safe at the family table.

    The brief asks for family-friendly plain English
    with no brands or links, in at most 120 characters.
    The check keeps the line inside that limit, on one
    line, and free of any web address.
    """
    return len(text) <= 120 and "\n" not in text and "http" not in text.lower()


def crumb_evidence(text: str = ENTRY) -> str:
    """Return how the eater handles the physical evidence.

    A weak excuse pretends there are no crumbs. This
    one claims them proudly, crumbs and all, which is
    what makes the heroic rescue story hold together:
    the eater accepts the evidence and calls it proof
    of the sacrifice instead of proof of the snack.
    """
    if "crumbs" in text.lower():
        return "crumbs-claimed"
    return "crumbs-denied"


def stale_logic_note() -> str:
    """Return a short note on why the excuse almost works.

    A cookie left alone really does go stale, so the
    rescue story has one true fact at its centre. The
    joke is how grandly the eater describes eating
    it anyway, crumbs included.
    """
    return "One true fact, worn like a medal: staleness is real."


def main() -> None:
    # Verify the single-line shape and the heroic excuse frame.
    assert len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    assert excuse_frame(ENTRY) == "heroic-rescue"
    assert crumb_evidence() == "crumbs-claimed"
    assert family_friendly()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {excuse_signature()})")
    print(stale_logic_note())


if __name__ == "__main__":
    main()
