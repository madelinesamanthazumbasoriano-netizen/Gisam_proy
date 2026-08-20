from providers.factory import optional_llm

def test_no_llm_without_config(monkeypatch):
    for k in ('GISAM_LLM_BASE_URL','GISAM_LLM_API_KEY','GISAM_LLM_MODEL'):
        monkeypatch.delenv(k,raising=False)
    assert optional_llm() is None
