def test_settings_reads_token_from_env(settings):
    assert settings.telegram_bot_token_value == "123:ABC_DEF"


def test_default_log_level_is_info(settings):
    assert settings.log_level == "INFO"
