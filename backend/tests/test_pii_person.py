
from app.pii.detector import detect_pii


def test_detect_person_after_my_name_is():
    text = "My name is Rahul Sharma"

    result = detect_pii(text)

    assert any(
        item["entity_type"] == "PERSON"
        and item["value"] == "Rahul Sharma"
        for item in result
    )


def test_detect_person_after_name_label():
    text = "Name: Priya Deshmukh"

    result = detect_pii(text)

    assert any(
        item["entity_type"] == "PERSON"
        and item["value"] == "Priya Deshmukh"
        for item in result
    )


def test_detect_person_after_honorific():
    text = "Contact Mr. Amit Patel"

    result = detect_pii(text)

    assert any(
        item["entity_type"] == "PERSON"
        and item["value"] == "Amit Patel"
        for item in result
    )


def test_detect_person_after_contact_label():
    text = "Contact: Sneha Kulkarni"

    result = detect_pii(text)

    assert any(
        item["entity_type"] == "PERSON"
        and item["value"] == "Sneha Kulkarni"
        for item in result
    )


def test_detect_person_with_dr_honorific():
    text = "Dr. Anil Kumar"

    result = detect_pii(text)

    assert any(
        item["entity_type"] == "PERSON"
        and item["value"] == "Anil Kumar"
        for item in result
    )


def test_ignore_unlabelled_name():
    text = "Rahul Sharma lives in Pune"

    result = detect_pii(text)

    assert not any(
        item["entity_type"] == "PERSON"
        for item in result
    )


def test_person_offsets_are_correct():
    text = "My name is Rahul Sharma"

    result = detect_pii(text)

    person = next(
        item for item in result
        if item["entity_type"] == "PERSON"
    )

    assert text[person["start"]:person["end"]] == "Rahul Sharma"


def test_ignore_lowercase_name():
    text = "My name is rahul sharma"

    result = detect_pii(text)

    assert not any(
        item["entity_type"] == "PERSON"
        for item in result
    )



def test_detect_person_with_initials():
    text = "My name is R. K. Sharma"

    result = detect_pii(text)

    assert any(
        item["entity_type"] == "PERSON"
        and item["value"] == "R. K. Sharma"
        for item in result
    )


def test_detect_person_with_multiple_initials():
    text = "Name: A P J Abdul Kalam"

    result = detect_pii(text)

    assert any(
        item["entity_type"] == "PERSON"
        and item["value"] == "A P J Abdul Kalam"
        for item in result
    )


def test_detect_hyphenated_person_name():
    text = "Name: Mary-Jane D'Souza"

    result = detect_pii(text)

    assert any(
        item["entity_type"] == "PERSON"
        and item["value"] == "Mary-Jane D'Souza"
        for item in result
    )


def test_detect_person_name_in_devanagari():
    text = "Name: प्रिया देशमुख"

    result = detect_pii(text)

    assert any(
        item["entity_type"] == "PERSON"
        and item["value"] == "प्रिया देशमुख"
        for item in result
    )
