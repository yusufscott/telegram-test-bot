from telegram_test_bot.filters.logging.redact_telegram_bot_token import RedactTelegramBotTokenFilter


def test_redacts_in_msg_and_message_and_dict_args(make_log_record, token_url):
    f = RedactTelegramBotTokenFilter()
    r = make_log_record(token_url["bot_url"])
    r.args = {"u": token_url["bot_url"]}
    r.message = token_url["file_url"]

    f.filter(r)

    assert token_url["token"] not in r.msg
    assert token_url["token"] not in r.message
    assert token_url["token"] not in str(r.args)


def test_redacts_in_tuple_args_and_preserves_non_strings(make_log_record, token_url):
    """
    Covers tuple args path (line 40) and scrub() non-string return (line 37).
    """
    f = RedactTelegramBotTokenFilter()
    r = make_log_record("URL: %s %s", args=(token_url["bot_url"], 123))

    f.filter(r)

    assert token_url["token"] not in str(r.args)
    assert "REDACTED:TOKEN" in str(r.args)
    assert 123 in r.args


def test_redacts_in_scalar_args(make_log_record, token_url):
    """
    Covers scalar args fallback (line 43).
    """
    f = RedactTelegramBotTokenFilter()
    r = make_log_record("URL: %s", args=token_url["file_url_upper"])

    f.filter(r)

    assert token_url["token"] not in str(r.args)
    assert "REDACTED:TOKEN" in str(r.args)


def test_non_string_msg_is_ignored(make_log_record):
    """
    Covers msg non-str branch (the 20->23 branch edge).
    """
    f = RedactTelegramBotTokenFilter()
    r = make_log_record(12345)

    f.filter(r)

    assert r.msg == 12345
