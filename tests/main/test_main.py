from telegram_test_bot import main as main_module


def test_main_builds_app_and_runs_polling(mocker, monkeypatch):
    # Settings requires TELEGRAM_BOT_TOKEN
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "123:ABC_DEF")

    # Mock Settings()
    settings_instance = mocker.Mock()
    settings_cls = mocker.patch.object(
        main_module, "Settings", return_value=settings_instance
    )

    # Mock configure_logging
    configure_logging = mocker.patch.object(main_module, "configure_logging")

    # Mock build_app -> returns app
    app_instance = mocker.Mock()
    build_app = mocker.patch.object(
        main_module, "build_app", return_value=app_instance
    )

    # Execute
    main_module.main()

    # Assertions (wiring)
    settings_cls.assert_called_once_with()
    configure_logging.assert_called_once_with(settings_instance)
    build_app.assert_called_once_with(settings_instance)
    app_instance.run_polling.assert_called_once_with()
