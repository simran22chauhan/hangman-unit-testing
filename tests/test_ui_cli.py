def test_ui_module_imports():
    import src.hangman.ui_cli as ui
    assert hasattr(ui, "run")
