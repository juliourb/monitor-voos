"""Diagnóstico temporário: o que o Google devolve em ds:1 quando a fli acusa 'shape changed'."""
import json
from fli.models import Airport, FlightSearchFilters, FlightSegment, PassengerInfo, SeatType, MaxStops, SortBy
from fli.search._tfs import build_tfs, page_url, extract_payload
from fli.search.client import get_client

def filtro(ori, dst, d, ms=MaxStops.ONE_STOP_OR_FEWER):
    return FlightSearchFilters(passenger_info=PassengerInfo(adults=1),
        flight_segments=[FlightSegment(departure_airport=[[Airport[o], 0] for o in ori],
                                       arrival_airport=[[Airport[x], 0] for x in dst], travel_date=d)],
        seat_type=SeatType.ECONOMY, stops=ms, sort_by=SortBy.CHEAPEST)

casos = [
    ("multi BRL pt-BR", filtro(["MCZ","AJU"], ["GRU","CGH","VCP"], "2027-02-05"), ("BRL","pt-BR","BR")),
    ("MCZ-GRU BRL pt-BR", filtro(["MCZ"], ["GRU"], "2027-02-05"), ("BRL","pt-BR","BR")),
    ("MCZ-GRU USD en", filtro(["MCZ"], ["GRU"], "2027-02-05"), ("USD","en","US")),
    ("multi any stops", filtro(["MCZ","AJU"], ["GRU","CGH","VCP"], "2027-02-05", MaxStops.ANY), ("BRL","pt-BR","BR")),
    ("JFK-LAX USD en", filtro(["JFK"], ["LAX"], "2027-02-05"), ("USD","en","US")),
]
c = get_client()
for nome, f, (cur, lang, ctry) in casos:
    url = page_url(build_tfs(f), cur, lang, ctry)
    r = c.get(url, impersonate="chrome", allow_redirects=True)
    p = extract_payload(r.text)
    print(f"\n== {nome}: HTTP {r.status_code} final={str(r.url)[:60]} len_html={len(r.text)}")
    if p is None:
        print("   sem ds:1"); continue
    print("   type", type(p).__name__, "len", len(p) if isinstance(p, list) else "-")
    if isinstance(p, list):
        for i, x in enumerate(p[:8]):
            s = json.dumps(x, ensure_ascii=False)
            print(f"   [{i}] {type(x).__name__} {s[:160]}")
