"""Red flags that code can find without the AI. Links are judged by their address, never opened."""

import re
from urllib.parse import urlsplit

from .addresses import (
    AGENCY_NAMES,
    COMMON_ENDINGS,
    COMPANY_DOMAINS,
    GOVERNMENT_NOTICE,
    GOVERNMENT_SENDER,
    KOREAN_COMPANIES,
)
from .reader import Reason

# Korean words stand right against a link, and \b or \w would count them as part of it.
_LINK_CHARACTER = r"[^\s<>\"'가-힣]"
_START = r"(?<![@a-z0-9_-])(?<![a-z0-9]\.)"
_END = r"(?![a-z0-9-]|\.[a-z0-9])"
LINK = re.compile(
    rf"https?://{_LINK_CHARACTER}+"
    rf"|{_START}(?:[a-z0-9-]+\.)+[a-z]{{2,24}}/{_LINK_CHARACTER}*"
    rf"|{_START}(?:[a-z0-9-]+\.){{2,}}[a-z]{{2,24}}{_END}"
    rf"|{_START}[a-z0-9-]+\.(?:{'|'.join(COMMON_ENDINGS)}){_END}"
)
# Texts in Korea start with the sender's name in brackets, as in "[대한통운]".
SENDER = re.compile(r"[\[【〔<({]([^\]】〕>)}]{2,30})[\]】〕>)}]")
GOVERNMENT = "government"


def find_red_flags(text: str) -> list[Reason]:
    text = text.lower()
    links = dict.fromkeys(link.rstrip(".,!?)]:;") for link in LINK.findall(text))
    sender = _claimed_sender(text)
    return [flag for link in links if (flag := check_link(link, sender))]


def check_link(link: str, sender: str | None = None) -> Reason | None:
    """Judge a link by its address. The sender is a known company, GOVERNMENT, or None."""
    try:
        url = urlsplit(link if "://" in link else f"https://{link}")
        host = url.hostname or ""
    except ValueError:
        return Reason(ko="주소를 이상하게 써 놓았어요.", en="The link is malformed.")

    if _is_real(host):
        return None
    if company := _imitated_company(host) or (sender if sender in COMPANY_DOMAINS else None):
        real = COMPANY_DOMAINS[company][0]
        return Reason(
            ko=f"{company}의 원래 주소와 달라요. (원래: {real}, 이 문자: {host})",
            en=f"The real address is {real}, not {host}.",
        )
    # Anyone can register an address under or.kr, but many public agencies really use one.
    claims_government = sender == GOVERNMENT and not host.endswith(".or.kr")
    if claims_government or re.search(rf"(^|[.-])({'|'.join(AGENCY_NAMES)})([.-]|$)", host):
        return Reason(
            ko=f"정부 주소가 아니에요. 진짜는 go.kr이나 .gov로 끝나요. (이 문자: {host})",
            en=f"Not a government site. Real ones end in go.kr or .gov, not {host}.",
        )
    return None


def _claimed_sender(text: str) -> str | None:
    names = re.sub(r"[^0-9a-z가-힣]", "", " ".join(SENDER.findall(text)))
    for company, domains in KOREAN_COMPANIES.items():
        if company in names or any(len(name) >= 5 and name in names for name in _names_in(domains)):
            return company
    is_government = GOVERNMENT_SENDER.search(names) or GOVERNMENT_NOTICE.search(text)
    return GOVERNMENT if is_government else None


def _is_real(host: str) -> bool:
    if re.search(r"(^|\.)(go\.kr|gov(\.[a-z]{2})?)$", host):
        return True
    domains = [domain for known in COMPANY_DOMAINS.values() for domain in known]
    return any(host == domain or host.endswith(f".{domain}") for domain in domains)


def _imitated_company(host: str) -> str | None:
    words = re.split(r"[.-]", host)
    joined = host.replace("-", "")
    for company, domains in COMPANY_DOMAINS.items():
        # Short names also appear inside ordinary words, such as "ups" in "groups".
        if any(name in words or (len(name) >= 6 and name in joined) for name in _names_in(domains)):
            return company
    return None


def _names_in(domains: tuple[str, ...]) -> list[str]:
    return [domain.split(".")[0].replace("-", "") for domain in domains]
