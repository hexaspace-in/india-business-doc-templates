import pytest

from doc_templates import MissingFields, list_templates, load, placeholders, render, to_html


def test_all_templates_load_and_have_placeholders():
    names = list_templates()
    assert {"quotation_acceptance", "change_order", "handover_certificate", "work_order", "payment_reminder",
            "extension_of_time_notice", "client_nda"} <= set(names)
    for n in names:
        assert placeholders(load(n)), n


def test_strict_and_loose_fill():
    with pytest.raises(MissingFields) as e:
        render("payment_reminder", {"client_name": "Sample Client"})
    assert "due_now" in e.value.fields
    text = render("payment_reminder", {"client_name": "Sample Client"}, strict=False)
    assert "Sample Client" in text and "{" not in text


def test_html():
    vals = {p: "X" for p in placeholders(load("payment_reminder"))}
    h = to_html(render("payment_reminder", vals), title="Reminder")
    assert "<table>" in h and "<h1>Payment Reminder</h1>" in h
