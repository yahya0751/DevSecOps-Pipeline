"""Hooks for zap-baseline.py (loaded inside the ZAP container)."""

WORK_DIR = "/zap/wrk"


def zap_started(zap, target):
    """Visit every route in urls.txt, because the spider only follows links."""
    with open(f"{WORK_DIR}/urls.txt") as f:
        urls = [target.rstrip("/") + line.strip() for line in f if line.strip()]
    for url in urls:
        zap.core.access_url(url)
    seen = {u.rstrip("/") for u in zap.core.urls()}
    missing = [u for u in urls if u.rstrip("/") not in seen]
    if missing or not urls:
        raise RuntimeError(f"ZAP could not reach these routes: {missing or 'none listed'}")
    print("Routes visited:", ", ".join(urls))


def zap_pre_shutdown(zap):
    """The baseline script has no SARIF option, so ask ZAP for it directly."""
    zap.reports.generate(
        title="ZAP baseline scan",
        template="sarif-json",
        reportdir=WORK_DIR,
        reportfilename="zap.sarif.json",
    )
