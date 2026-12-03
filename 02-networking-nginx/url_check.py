import urllib.request
sites = [
    "https://google.com",
    "https://github.com",
    "https://thissitedoesnotexist12345.com"
]


for site in sites:
    try:
        response = urllib.request.urlopen(site, timeout=3)
        print("UP:", site, "-> Status:", response.getcode())
    except Exception:
        print("DOWN:", site, "-> Unreachable")
