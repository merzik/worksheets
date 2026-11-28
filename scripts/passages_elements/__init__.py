"""Passage helpers for character, setting, and order pages."""


def question(stem, correct, wrong1, wrong2, wrong3):
    return {
        "stem": stem,
        "correct": correct,
        "wrongs": [wrong1, wrong2, wrong3],
    }


def story(title, character, setting, text, characters, settings, events):
    """One story plus the three questions on the bottom of the page.

    characters: three wrong names. At least two of them appear in the story.
    settings: three wrong places.
    events: four sentences in the order they happen.
    """
    if len(characters) != 3:
        raise ValueError(f"{title!r} needs 3 other characters")
    if len(settings) != 3:
        raise ValueError(f"{title!r} needs 3 other settings")
    if len(events) != 4:
        raise ValueError(f"{title!r} needs 4 events")
    names = [character, *characters]
    places = [setting, *settings]
    if len(set(names)) != 4:
        raise ValueError(f"{title!r} needs 4 different character choices")
    if len(set(places)) != 4:
        raise ValueError(f"{title!r} needs 4 different settings")
    if len(set(events)) != 4:
        raise ValueError(f"{title!r} needs 4 different events")
    return {
        "title": title,
        "character": character,
        "setting": setting,
        "text": text.strip(),
        "questions": [
            question("Who is the main character?", character, *characters),
            question("What is the setting?", setting, *settings),
        ],
        "events": list(events),
    }
