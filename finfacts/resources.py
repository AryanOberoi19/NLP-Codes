# FinFacts - linguistic resources
# These dictionaries *are* the model. No weights are learned from data.

# Company gazetteer
_COMPANIES = {
    "INFY": "infosys|infy",
    "TCS": "tcs|tata consultancy",
    "WIPRO": "wipro",
    "HCLTECH": "hcl technologies|hcl tech",
    "TECHM": "tech mahindra",
    "LTIM": "ltimindtree|lti mindtree",
    "PERSISTENT": "persistent systems",
    "COFORGE": "coforge",
    "HDFCBANK": "hdfc bank",
    "ICICIBANK": "icici bank|icici",
    "SBIN": "state bank of india|sbi",
    "AXISBANK": "axis bank",
    "KOTAKBANK": "kotak mahindra bank|kotak",
    "INDUSINDBK": "indusind bank",
    "IDFCFIRSTB": "idfc first bank|idfc first",
    "BANDHANBNK": "bandhan bank",
    "FEDERALBNK": "federal bank",
    "AUBANK": "au small finance bank|au small finance",
    "BANKBARODA": "bank of baroda",
    "PNB": "punjab national bank",
    "CANBK": "canara bank",
    "BAJFINANCE": "bajaj finance",
    "CHOLAFIN": "cholamandalam",
    "SHRIRAMFIN": "shriram finance",
    "MUTHOOTFIN": "muthoot finance",
    "MARUTI": "maruti suzuki|maruti",
    "TATAMOTORS": "tata motors",
    "MM": "mahindra and mahindra",
    "BAJAJAUTO": "bajaj auto",
    "HEROMOTOCO": "hero motocorp",
    "EICHERMOT": "eicher motors",
    "TVSMOTOR": "tvs motor",
    "ASHOKLEY": "ashok leyland",
    "TATASTEEL": "tata steel",
    "JSWSTEEL": "jsw steel",
    "HINDALCO": "hindalco",
    "VEDL": "vedanta",
    "RELIANCE": "reliance industries|reliance|ril",
    "ONGC": "ongc",
    "NTPC": "ntpc",
    "POWERGRID": "power grid",
    "COALINDIA": "coal india",
    "BPCL": "bpcl|bharat petroleum",
    "IOC": "indian oil",
    "TATAPOWER": "tata power",
    "TATACHEM": "tata chemicals",
    "TATACONSUM": "tata consumer",
    "BEL": "bharat electronics|bel",
    "HAL": "hindustan aeronautics|hal",
    "SUNPHARMA": "sun pharma",
    "DRREDDY": "dr reddys|dr reddy",
    "CIPLA": "cipla",
    "DIVISLAB": "divis labs|divis laboratories",
    "LUPIN": "lupin",
    "AUROPHARMA": "aurobindo pharma",
    "TORNTPHARM": "torrent pharma",
    "HINDUNILVR": "hindustan unilever|hul",
    "ITC": "itc",
    "NESTLEIND": "nestle india",
    "BRITANNIA": "britannia",
    "DABUR": "dabur",
    "MARICO": "marico",
    "GODREJCP": "godrej consumer",
    "ASIANPAINT": "asian paints",
    "ULTRACEMCO": "ultratech cement|ultratech",
    "SHREECEM": "shree cement",
    "AMBUJACEM": "ambuja cements|ambuja",
    "ACC": "acc",
    "GRASIM": "grasim",
    "LT": "larsen and toubro",
    "ADANIENT": "adani enterprises",
    "ADANIPORTS": "adani ports",
    "BHARTIARTL": "bharti airtel|airtel",
    "ZOMATO": "zomato|eternal",
    "PAYTM": "paytm|one97",
    "DMART": "avenue supermarts|dmart",
    "TITAN": "titan company",
}
TICKERS = {a: t for t, al in _COMPANIES.items() for a in al.split("|")}

METRICS = {
    "net profit": "profit", "profit after tax": "profit", "pat": "profit", "profit": "profit",
    "net loss": "loss", "losses": "loss", "loss": "loss",
    "revenue": "revenue", "topline": "revenue",
    "sales": "sales",
    "operating profit": "operating profit", "ebitda": "operating profit",
    "margins": "margin", "margin": "margin",
    "net interest income": "net interest income", "nii": "net interest income",
    "gross npa": "bad loans", "bad loans": "bad loans", "npas": "bad loans", "npa": "bad loans",
    "order book": "order book", "orders": "orders",
    "volumes": "volumes", "volume": "volumes",
    "subscribers": "subscribers",
    "deposits": "deposits",
    "debt": "debt",
    "expenses": "expenses", "costs": "costs",
    "shares": "share price", "stock": "share price",
}

# Metrics where a RISE is bad news and a FALL is good news
INVERSE_METRICS = {"loss", "bad loans", "debt", "expenses", "costs"}

UP_WORDS = set("""rise rises rose rising jump jumps jumped surge surges surged
climb climbs climbed grow grows grew gain gains gained soar soars soared
advance advances advanced increase increases increased improve improves
improved expand expands expanded widen widens widened double doubles doubled
beat beats up higher zoom zooms spike spikes rally rallies rallied""".split())

DOWN_WORDS = set("""fall falls fell falling drop drops dropped decline declines
declined slump slumps slumped plunge plunges plunged slip slips slipped
tumble tumbles tumbled sink sinks sank decrease decreases decreased shrink
shrinks shrank narrow narrows narrowed contract contracts contracted miss
misses missed down lower dip dips dipped halve halves halved crash crashes
crashed""".split())

FLAT_WORDS = {"flat", "unchanged", "steady", "stable", "muted", "static"}

MONTHS = ("january|february|march|april|may|june|july|august|september|"
          "october|november|december")
