import pytest

from hyojason.scam import ReaderError

from .conftest import picture


def ask(browser, image: bytes):
    return browser.post("/api/messages", files={"image": image})


def test_a_screenshot_is_explained(browser, reader):
    reader.returns("scam")
    response = ask(browser, picture())
    assert response.status_code == 200
    assert response.json() == {
        "verdict": "scam",
        "summary": "무슨 말인지",
        "reasons": [{"ko": "AI가 든 이유", "en": "The AI's reason"}],
    }


def test_an_ordinary_message_needs_no_reasons(browser):
    assert ask(browser, picture()).json()["reasons"] == []


@pytest.mark.parametrize("problem", ["no key", "error", "not a message"])
def test_the_app_says_when_it_could_not_read(app, browser, reader, problem):
    if problem == "no key":
        app.state.reader = None
    elif problem == "error":
        reader.reading = ReaderError("overloaded")
    else:
        reader.returns("ordinary", is_message=False)
    assert ask(browser, picture()).json() == {"verdict": "unread", "summary": "", "reasons": []}


@pytest.mark.parametrize("image", [b"not an image", picture()[:200], picture((9000, 9000))])
def test_a_bad_image_is_refused_before_it_costs_anything(browser, reader, image):
    response = ask(browser, image)
    assert (response.status_code, response.json()) == (422, {"code": "invalid_image"})
    assert reader.calls == 0


def test_an_image_is_required(browser):
    response = browser.post("/api/messages")
    assert (response.status_code, response.json()) == (422, {"code": "invalid_input"})


def test_large_uploads_are_refused(browser):
    assert ask(browser, b"x" * (11 * 1024 * 1024)).status_code == 413
