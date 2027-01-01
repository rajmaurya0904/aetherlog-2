# Test docker-compose.yml validity
import yaml


def test_docker_compose_valid():
    with open("examples/docker-compose.yml") as f:
        config = yaml.safe_load(f)
    assert isinstance(config, dict)
    assert "services" in config
    services = config["services"]
    assert "web" in services
    assert services["web"]["image"] == "nginx:latest"
    assert "db" in services
    assert services["db"]["image"] == "postgres:latest"
