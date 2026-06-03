from github import GithubClient
import pytest




@pytest.fixture
def GIT_client():
    return GithubClient()


def test_get_user(GIT_client):
    response = GIT_client.get_user("octocat")
    data = response.json()
    assert response.status_code == 200
    assert data['login']=="octocat"
    assert 'id' in data
    assert 'type' in data
    assert 'public_repos' in data


def test_get_repos(GIT_client):
    response = GIT_client.get_repos('octocat')
    data = response.json()
    assert response.status_code == 200
    assert len(data) > 0
    for repo in data:
        assert 'name' in repo
        assert 'html_url' in repo
        assert 'language' in repo


def test_search_repos(GIT_client):
    response = GIT_client.search_repos()
    data = response.json()
    assert response.status_code == 200
    assert data['total_count'] > 0
    assert len(data['items']) == 5
    for repo in data['items']:
        assert 'full_name' in repo
        assert 'stargazers_count' in repo


def test_get_gist(GIT_client):
    response = GIT_client.get_gist()
    data = response.json()
    assert len(data) == 3
    assert response.status_code == 200
    for gist in data:
        assert 'description' in gist
        assert 'files' in gist
        assert 'id' in gist


def test_rate_limit(GIT_client):
    response = GIT_client.rate_limit()
    data = response.json()
    assert response.status_code == 200
    assert 'rate' in data
    assert data['rate']['limit'] >=60


def test_not_found_user(GIT_client):
    response = GIT_client.get_user('thisisafakeuser123456789xy')
    assert response.status_code ==404
