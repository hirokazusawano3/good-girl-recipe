import os

TEXT = """Good Girl, Inspired: A Kitchen Perfumery Recipe (100 g batch)
Blend: perfumer's alcohol 67 g, vanilla accord 9 g, tonka bean tincture 7 g, coffee extract 5 g, tuberose accord 5 g, jasmine sambac accord 3 g, cacao extract 2 g, almond accord 2 g.
Almond opens soft and nutty, then coffee darkens it; tuberose bridges the bitter top into the creamy heart, jasmine sambac keeps the white flowers luminous, and tonka, cacao, and vanilla melt together underneath as the warm, gourmand base that lingers.
Mix: 1) Add the extracts, tincture, and accords to a clean glass bottle. 2) Swirl for 30 seconds. 3) Pour in the alcohol slowly, cap, and shake once. 4) Label with the date. Rest in a cool, dark drawer for 14 days, shaking every 2 days, so the tuberose settles and the tonka turns smooth, not sharp.
Safety: patch test first - one drop on the inner elbow, wait 24 hours, stop if redness or itching appears. Keep away from eyes, broken skin, children, and flames; never drink it."""


# Construction notes: unlike a coffee-led blend, this one is weighed
# almond-first so the nutty opening is read before the coffee darkens it,
# and the base is a three-way melt (tonka, cacao, vanilla) rather than
# woods - that gourmand base is the whole character of the original.


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
