from stage16_readiness import check

def test_stage16_requires_staging():
    # In a clean CI environment this should report missing config, not crash.
    missing = check()
    assert isinstance(missing, list)
