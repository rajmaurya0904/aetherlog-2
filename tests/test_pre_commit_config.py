# Test pre-commit config validity
import yaml


def test_pre_commit_config_valid():
    with open(".pre-commit-config.yaml") as f:
        config = yaml.safe_load(f)
    assert isinstance(config, dict)
    assert "repos" in config
    repos = config["repos"]
    repo_urls = [r["repo"] for r in repos]
    assert any("black" in url for url in repo_urls)
    assert any("isort" in url for url in repo_urls)
    assert any("flake8" in url for url in repo_urls)

