import requests
import json
import time
import sys

headers = {
    'Authorization' : 'Bearer KEY'
}

def save_to_json(filename, data):
    with open(filename, 'w') as f:
        json.dump(data, f)


def search_repositories(query, language=None, stars=None, forks=None, per_page=30, page = 1):
    url = 'https://api.github.com/search/repositories'
    params = {
        'q': query,
        'sort': 'stars',  # You can sort by 'stars', 'forks', or 'updated'.
        'order': 'desc',  # 'desc' for descending order, 'asc' for ascending order.
        'per_page': per_page,  # Maximum of 100 items per page.
        'page': page,  # The page number to retrieve.
    }

    if language:
        params['language'] = language

    if stars:
        params['stars'] = stars

    if forks:
        params['forks'] = forks

    response = requests.get(url, headers=headers, params=params)

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code}")
        return None
    
#Nothing before jan 2016

arg1 = int(sys.argv[1])
arg2 = int(sys.argv[2])

stars_min = 100
stars_max = arg2
stars_query = f'{stars_min}..{stars_max}'
languages_to_search = ['c', 'c++', 'java', 'c#', 'go', 'java', 'javascript', 'php', 'python', 'ruby', 'scala', 'swift', 'typescript']
language_query = 'language:' + '+'.join(languages_to_search)
query = 'is:public size:>=10000 created:2016-01-01..2022-01-01 stars:' + stars_query + ' ' + language_query
star_counts = []
for i in range(1,11):
    result = search_repositories(query, per_page=100, page = i)

    if result:
        del result['incomplete_results']
        del result['total_count']
        name = f"search_resultstest{i+(arg1*10)}.json"
        #name = f"x{i+(arg1*10)}.json"
        save_to_json(name, result)
        for repo in result['items']:
            star_counts.append(repo['stargazers_count'])
        
    if i == 10:
        print(star_counts[-1])
    

#note for next workings - edit the runner program to update the ranges and handle files / errors, once that works add final filters and test.


