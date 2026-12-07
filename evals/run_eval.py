"""Evaluatie van de documentcontrole: draait de testset door Claude en meet
nauwkeurigheid, snelheid en kosten.

Gebruik:
    pip install anthropic
    set ANTHROPIC_API_KEY=...        (Windows)   /  export ANTHROPIC_API_KEY=...
    python evals/run_eval.py --prijs-in 3 --prijs-uit 15

--prijs-in / --prijs-uit: prijs in dollar per miljoen tokens van het gekozen model.
"""
import argparse
import json
import pathlib
import time

import anthropic

SYSTEEM = """Je controleert Nederlandse facturen voor een mkb-bedrijf.
Geef status:
- OK: alles klopt (rekensommen, btw-bedrag, totaal, KvK- en btw-nummer aanwezig).
- FOUT: er zit aantoonbaar een rekenfout in (regel, subtotaal, btw of totaal).
- TWIJFEL: er ontbreekt verplichte informatie of het is geen echte factuur.
Bij twijfel kies je TWIJFEL. Gok nooit. Een mens kijkt daarna mee."""

TOOL = {
    "name": "beoordeling",
    "description": "Uitslag van de factuurcontrole.",
    "input_schema": {
        "type": "object",
        "properties": {
            "status": {"type": "string", "enum": ["OK", "FOUT", "TWIJFEL"]},
            "problemen": {"type": "array", "items": {"type": "string"}},
        },
        "required": ["status", "problemen"],
    },
}


def beoordeel(client, model, tekst):
    r = client.messages.create(
        model=model,
        max_tokens=500,
        system=SYSTEEM,
        tools=[TOOL],
        tool_choice={"type": "tool", "name": "beoordeling"},
        messages=[{"role": "user", "content": tekst}],
    )
    uitslag = next(b.input for b in r.content if b.type == "tool_use")
    return uitslag, r.usage


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="claude-sonnet-5-5")
    p.add_argument("--prijs-in", type=float, default=0.0)
    p.add_argument("--prijs-uit", type=float, default=0.0)
    a = p.parse_args()

    pad = pathlib.Path(__file__).with_name("cases.jsonl")
    cases = [json.loads(r) for r in pad.read_text(encoding="utf-8").splitlines() if r.strip()]
    client = anthropic.Anthropic()

    goed, tok_in, tok_uit, tijden = 0, 0, 0, []
    for c in cases:
        t0 = time.time()
        uitslag, usage = beoordeel(client, a.model, c["tekst"])
        tijden.append(time.time() - t0)
        tok_in += usage.input_tokens
        tok_uit += usage.output_tokens
        ok = uitslag["status"] == c["verwacht"]
        goed += ok
        print(f"{c['id']}  verwacht {c['verwacht']:8} kreeg {uitslag['status']:8} {'✓' if ok else '✗'}  {'; '.join(uitslag['problemen'])[:80]}")

    n = len(cases)
    kosten = (tok_in * a.prijs_in + tok_uit * a.prijs_uit) / 1_000_000
    print(f"\nNauwkeurigheid: {goed}/{n} ({goed / n:.0%})")
    print(f"Gem. tijd per document: {sum(tijden) / n:.1f} s")
    print(f"Tokens: {tok_in} in / {tok_uit} uit")
    if kosten:
        print(f"Kosten testset: ${kosten:.4f}  (~${kosten / n * 500:.2f} per 500 documenten per maand)")


if __name__ == "__main__":
    main()
