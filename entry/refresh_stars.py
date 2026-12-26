"""Fetch only public GitHub data. No visitor or device information is needed."""
import json
import os
import time
from pathlib import Path
from urllib.request import HTTPRedirectHandler, Request, build_opener

REPO = 'NII-AI-Labs/roomii'


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def publish(repo, directory):
    stars = repo.get('stargazers_count')
    if repo.get('full_name') != REPO or type(stars) is not int or not 0 <= stars <= 2**53 - 1:
        raise ValueError('Invalid GitHub repository or star count')
    data = {'stars': stars, 'updated': time.time_ns() // 1_000_000}
    pending = directory / '.stars.tmp'
    pending.write_text(json.dumps(data) + '\n', encoding='ascii')
    pending.replace(directory / 'stars.json')


if __name__ == '__main__':
    request = Request('https://api.github.com/repos/' + REPO, headers={
        'User-Agent': 'Roomii-Entry',
        'Accept': 'application/vnd.github+json',
    })
    with build_opener(NoRedirect).open(request, timeout=10) as response:
        publish(json.loads(response.read(131072)), Path(os.environ['RUNTIME_DIRECTORY']))
