"""Whom scammers pretend to be, their real addresses, and other facts about addresses."""

import re

# The first address of each company is the one to show.
KOREAN_COMPANIES = {
    "대한통운": ("cjlogistics.com", "cj.net", "doortodoor.co.kr"),
    "한진택배": ("hanjin.com", "hanjin.co.kr"),
    "롯데택배": ("lotteglogis.com",),
    "로젠택배": ("ilogen.com",),
    "쿠팡": ("coupang.com", "coupa.ng", "coupangeats.com", "coupangplay.com"),
    "네이버": ("naver.com", "naver.me", "navercorp.com"),
    "카카오톡": ("kakao.com", "kakaocorp.com", "kko.to"),
    "카카오뱅크": ("kakaobank.com",),
    "카카오페이": ("kakaopay.com", "kakaopaysec.com"),
    "토스뱅크": ("tossbank.com", "toss.im", "tossinvest.com"),
    "국민은행": ("kbstar.com",),
    "신한은행": ("shinhan.com", "shinhansec.com", "shinhanlife.co.kr"),
    "우리은행": ("wooribank.com",),
    "하나은행": ("kebhana.com", "hanabank.com"),
    "기업은행": ("ibk.co.kr",),
    "농협은행": ("nonghyup.com", "nonghyupmall.com"),
    "농협카드": ("nonghyup.com",),
    "국민카드": ("kbcard.com",),
    "신한카드": ("shinhancard.com",),
    "삼성카드": ("samsungcard.com",),
    "현대카드": ("hyundaicard.com",),
    "롯데카드": ("lottecard.co.kr",),
    "우리카드": ("wooricard.com",),
    "하나카드": ("hanacard.co.kr",),
    "비씨카드": ("bccard.com",),
    "코인원": ("coinone.co.kr",),
    "업비트": ("upbit.com",),
    "빗썸": ("bithumb.com",),
    "건강보험공단": ("nhis.or.kr",),
    "국민건강보험": ("nhis.or.kr",),
    "국민연금": ("nps.or.kr",),
}
COMPANY_DOMAINS = KOREAN_COMPANIES | {
    "Amazon": ("amazon.com", "amazonaws.com"),
    "Apple": ("apple.com", "apple.co"),
    "Bank of America": ("bankofamerica.com",),
    "Chase": ("chase.com",),
    "Citibank": ("citi.com", "citibank.com", "citibankonline.com"),
    "Coinbase": ("coinbase.com",),
    "Costco": ("costco.com",),
    "DHL": ("dhl.com",),
    "Facebook": ("facebook.com", "facebookmail.com"),
    "FedEx": ("fedex.com",),
    "Google": ("google.com",),
    "iCloud": ("icloud.com",),
    "Instagram": ("instagram.com",),
    "Microsoft": ("microsoft.com", "microsoftonline.com"),
    "Netflix": ("netflix.com",),
    "PayPal": ("paypal.com", "paypal.me"),
    "T-Mobile": ("t-mobile.com",),
    "UPS": ("ups.com",),
    "USPS": ("usps.com",),
    "Venmo": ("venmo.com",),
    "Verizon": ("verizon.com", "verizonwireless.com"),
    "Walmart": ("walmart.com",),
    "Wells Fargo": ("wellsfargo.com",),
    "WhatsApp": ("whatsapp.com",),
    "Zelle": ("zellepay.com", "zelle.com"),
}
AGENCY_NAMES = (
    "dmv", "edd", "efine", "epost", "go[.-]kr", "gov", "gov24", "hometax", "irs", "medicare",
    "minwon", "minwon24", "nhis", "nts", "police", "ssa",
)  # fmt: skip
GOVERNMENT_SENDER = re.compile(
    r"정부|국세청|홈택스|관세청|경찰|검찰|법원|우체국|우정사업|질병관리청|민원|건강검진|공단검진"
)
GOVERNMENT_NOTICE = re.compile(
    r"과태료|범칙금|벌점|법규 ?위반|교통 ?위반|무단 ?투기|분리 ?수거 ?위반|소비 ?쿠폰"
    r"|(검진|진단).{0,8}(통 ?지|보고|내 ?용|진단서)"
    r"|(정부|재난|민생).{0,8}지원금|(국세|지방세|세금|건강보험).{0,6}환급",
    re.DOTALL,
)
COMMON_ENDINGS = {
    "app", "biz", "bond", "buzz", "cc", "cfd", "click", "club", "cn", "co", "com", "cyou", "edu",
    "fun", "gd", "gl", "gov", "gy", "help", "icu", "info", "io", "kr", "life", "link", "live", "ly",
    "me", "mobi", "monster", "net", "online", "org", "page", "quest", "rest", "sbs", "shop", "site",
    "space", "store", "support", "to", "top", "uk", "us", "vip", "win", "xyz",
}  # fmt: skip
