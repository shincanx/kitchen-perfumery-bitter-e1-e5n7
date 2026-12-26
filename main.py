"""
Midnight, Held Bitter — notes on ratio and mixing order.

The whole recipe turns on one decision: coffee is weighed heavier
than vanilla, 3.0 grams against 2.4 grams in a 30 gram batch.
That single inversion is what keeps this from reading as a sweet
gourmand with a coffee accent. Instead the coffee absolute leads,
bitter and roasted, and the vanilla only surfaces later, once the
top has burned off and the drydown settles on skin.
Jasmine at 1.2 grams and orange blossom at 0.9 grams form the
floral heart, present enough to lift the darkness but never so
loud that the composition turns into a white-floral perfume.
Pear accord, just 0.6 grams, is a glint rather than a fruit note,
and pink pepper at 0.3 grams adds a dry sparkle on first spray.
Patchouli 1.5 grams and cedarwood 1.8 grams are the wooden frame:
they give the coffee something to stand on during maceration and
keep the base from collapsing into syrup.
Mixing order matters as much as the weights. The heavy, resinous
materials — patchouli, cedar, coffee — go into half the alcohol
first, because they need the longest contact with solvent to
dissolve fully and stop throwing sediment later.
Vanilla joins next, stirred into an already dark solution so it
integrates instead of coating the vessel walls.
Jasmine and orange blossom follow; absolutes are viscous and
benefit from being folded into a mixture that is already moving.
Pear and pink pepper go in last, deliberately, because their
bright volatile facets are the first thing alcohol and agitation
would flatten if they sat through every earlier step.
Topping up with the remaining alcohol, capping, and shaking for
thirty seconds marries the phases without whipping in excess air.
Fourteen days of dark, cool maceration, shaken daily for the
first week, lets the coffee and patchouli round each other off.
Three undisturbed days of rest before filtering let any cloud
settle, so what reaches the bottle is clear and stable.
Safety is part of the formula, not an afterthought: patch-test,
wait a full day, keep it off broken skin and away from eyes,
avoid use in pregnancy, and remember it is flammable until dry.
"""

import os
from pathlib import Path

ENTRY = (
    "Midnight, Held Bitter (30g). Weigh: coffee absolute 3.0g, vanilla absolute 2.4g, "
    "jasmine absolute 1.2g, orange blossom absolute 0.9g, pear accord 0.6g, "
    "pink pepper oil 0.3g, patchouli oil 1.5g, cedarwood oil 1.8g, perfumer's alcohol 18.3g. "
    "Dissolve patchouli, cedar and coffee in half the alcohol; stir in vanilla, then jasmine "
    "and orange blossom; add pear and pink pepper last so the bright top survives; top up with "
    "the rest, cap, shake 30 seconds. Macerate 14 days dark and cool, shaking daily the first "
    "week, rest 3 days, filter if cloudy. Coffee stays ahead of vanilla, so it reads dark and "
    "bitter first, sweet only in the drydown. Patch-test inside the elbow, wait 24 hours; "
    "avoid broken skin, eyes, pregnancy; flammable until dry."
)


# Ingredient weights in grams, kept beside the text so the 30g
# batch total can be checked whenever the recipe is revised.
WEIGHTS_G = {
    "coffee absolute": 3.0,
    "vanilla absolute": 2.4,
    "jasmine absolute": 1.2,
    "orange blossom absolute": 0.9,
    "pear accord": 0.6,
    "pink pepper oil": 0.3,
    "patchouli oil": 1.5,
    "cedarwood oil": 1.8,
    "perfumer's alcohol": 18.3,
}


def main() -> None:
    # Guard the two hard limits before writing: the batch must sum
    # to 30.0g and the entry must stay within 1000 characters.
    assert abs(sum(WEIGHTS_G.values()) - 30.0) < 1e-9
    assert 1 <= len(ENTRY) <= 1000
    # Coffee deliberately outweighs vanilla; if a future edit ever
    # flips that, the bitter-first character is lost, so fail loud.
    assert WEIGHTS_G["coffee absolute"] > WEIGHTS_G["vanilla absolute"]
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
