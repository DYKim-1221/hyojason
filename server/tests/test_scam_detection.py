import time

import pytest

from hyojason.scam import assess
from hyojason.scam.rules import check_link, find_red_flags

FAKE_PARCEL = "[대한통운] 주소를 확인해 주세요 cj-help.top"


@pytest.mark.parametrize(
    ("text", "claude_says", "verdict"),
    [
        ("저녁 7시에 봐", "ordinary", "ordinary"),
        ("저녁 7시에 봐", "unsure", "unsure"),
        ("저녁 7시에 봐", "scam", "scam"),
        (FAKE_PARCEL, "ordinary", "unsure"),
        (FAKE_PARCEL, "scam", "scam"),
        ("[쿠팡] 배송 완료 https://coupa.ng/photo/1", "ordinary", "ordinary"),
        ("Shop at amazon.de or google.co.uk", "ordinary", "unsure"),
    ],
)
def test_rules_can_only_raise_doubt(reader, text, claude_says, verdict):
    reader.returns(claude_says, transcript=text)
    assert assess(reader, b"jpeg").verdict == verdict


def test_reasons_match_the_verdict(reader):
    assert assess(reader, b"jpeg").reasons == []
    reader.returns("ordinary", transcript=FAKE_PARCEL)
    [overruled] = assess(reader, b"jpeg").reasons
    reader.returns("scam", transcript=FAKE_PARCEL)
    reasons = assess(reader, b"jpeg").reasons
    assert [reason.ko for reason in reasons] == [overruled.ko, "AI가 든 이유"]


@pytest.mark.parametrize(
    "link",
    [
        "https://nhis.or.kr.check-kr.com/a",
        "minwon24.go-kr.net",
        "https://usps.com.track-info.com/a",
        "wells-fargo-login.com",
        "https://ca.dmv-gov.top/pay",
        "https://irs.gov-refund.com",
        "http://[bad",
    ],
)
def test_suspicious_links(link):
    assert check_link(link)


@pytest.mark.parametrize(
    "link",
    [
        "https://www.cjlogistics.com/ko/tool/parcel/tracking",
        "https://www.efine.go.kr",
        "https://m.kbcard.com/notice",
        "https://tools.usps.com/go",
        "https://www.irs.gov/refunds",
        "https://dmv.virginia.gov",
        "https://www.gov.uk/pay",
        "https://t-mobile.com/bill",
        "https://purchase-orders.com",  # contains "chase"
        "https://groups.com",  # contains "ups"
        "https://pineapple.com",
        "kp.org",
    ],
)
def test_ordinary_links(link):
    assert check_link(link) is None


@pytest.mark.parametrize(
    ("text", "reason"),
    [
        ("[Web발신]\n[CJ대한통운] 주소 확인:yesi-juso.com", "원래: cjlogistics.com"),
        ("(로젠택배) 배송 불가 http://1url.kr/abc", "원래: ilogen.com"),
        ("[COINONE] 해외 로그인 www.coin0ne.com", "원래: coinone.co.kr"),
        ("[경찰청교통민원24(이파인)] 위반 내용 utka.su/a", "go.kr"),
        ("2026년 건강검진\n통지서 보기:a1.yesi-juso.wiki", "go.kr"),
    ],
)
def test_a_link_has_to_belong_to_the_sender(text, reason):
    assert reason in find_red_flags(text)[0].ko


@pytest.mark.parametrize(
    "text",
    [
        "주소를 확인바랍니다.cj-help.co.kr에서",
        "track it at usps-help.top/a.",
        "track it at usps.parcel-fix.quest/a",
    ],
)
def test_suspicious_texts(text):
    assert find_red_flags(text)


@pytest.mark.parametrize(
    "text",
    [
        "건강검진 예약은 www.nhis.or.kr에서 하세요",
        "과태료 조회는 efine.go.kr입니다",
        "mail me@amazon-help.com",
        "Thanks.Amazon says hi",
        "자세히 보기 https://usps.com에서",
    ],
)
def test_ordinary_texts(text):
    assert find_red_flags(text) == []


@pytest.mark.parametrize("text", ["a", "a.", "a-", "http://", "["])
def test_no_input_makes_the_rules_slow(text):
    start = time.perf_counter()
    find_red_flags(text * (20_000 // len(text)))
    assert time.perf_counter() - start < 0.5
