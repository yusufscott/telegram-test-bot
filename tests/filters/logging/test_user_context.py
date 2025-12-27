from telegram_test_bot.filters.logging.user_context import UserContextFilter


def test_user_context_only_id(make_log_record):
    f = UserContextFilter()
    r = make_log_record(user_id=999)

    f.filter(r)

    assert r.user_ctx == "[id=999] "


def test_user_context_only_chat_type(make_log_record):
    f = UserContextFilter()
    r = make_log_record(chat_type="group")

    f.filter(r)

    assert r.user_ctx == "[chat=group] "


def test_user_context_empty_is_empty_string(make_log_record):
    f = UserContextFilter()
    r = make_log_record()

    f.filter(r)

    assert r.user_ctx == ""


def test_user_context_non_empty_always_ends_with_space(make_log_record):
    f = UserContextFilter()
    r = make_log_record(user_id=1)

    f.filter(r)

    assert r.user_ctx.endswith(" ")


def test_user_context_user_id_zero_is_included(make_log_record):
    f = UserContextFilter()
    r = make_log_record(user_id=0)

    f.filter(r)

    assert r.user_ctx == "[id=0] "


def test_user_context_fields_present_but_empty_strings_yields_empty(make_log_record):
    f = UserContextFilter()
    r = make_log_record(username="", chat_type="", user_id=None)

    f.filter(r)

    assert r.user_ctx == ""


def test_user_context_only_username(make_log_record):
    f = UserContextFilter()
    r = make_log_record(username="yusuf")

    f.filter(r)

    assert r.user_ctx == "[user=yusuf] "


def test_user_context_all_fields_ordered(make_log_record):
    f = UserContextFilter()
    r = make_log_record(username="yusuf", user_id=1, chat_type="private")

    f.filter(r)

    assert r.user_ctx == "[user=yusuf id=1 chat=private] "
