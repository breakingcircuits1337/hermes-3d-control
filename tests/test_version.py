def test_version_importable():
    from hermes_3dp_bridge import __version__

    assert __version__ == "0.1.0"
