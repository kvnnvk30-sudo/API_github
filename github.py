import requests


class GithubClient:
    def __init__(self):
        self.base_url = "https://api.github.com"
        self.headers = {'User-Agent': 'Python-QA-Automation',
    'Authorization': 'token ghp_YOUR_ACTUAL_TOKEN'}

    def get_user(self, username: str):
        url = f'{self.base_url}/users/{username}'
        return requests.get(url, headers=self.headers)

    def get_repos(self, username: str):
        url = f'{self.base_url}/users/{username}/repos'
        return requests.get(url, headers=self.headers)

    def search_repos(self):
        url = f'{self.base_url}/search/repositories'
        query_params = {
            'q': 'selenium language:python',
            'per_page': 5
        }
        return requests.get(url, params=query_params, headers=self.headers)

    def get_gist(self):
        url = f'{self.base_url}/gists/public?per_page=3'
        return requests.get(url, headers=self.headers)

    def rate_limit(self):
        url = f'{self.base_url}/rate_limit'
        return requests.get(url, headers=self.headers)