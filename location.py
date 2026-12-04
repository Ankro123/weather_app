import serpapi

def get_coordinates(serpapi_key, query):
    client = serpapi.Client(api_key=serpapi_key)
    params = {
        'engine':'google_maps',
        'q':query
    }
    try:
        results = client.search(params)
        place_results = results.get('place_results', results.get('local_results',[]))
        if isinstance(place_results, list):
            print('Select From the following:')
            for i, place in enumerate(place_results):
                print(f'{i}. addresss: {place["address"]}')
            choice = int(input())
            place_results = place_results[choice]
    except Exception as e:
        print(f'Error has occured {e}')
        exit()
        
    return place_results['gps_coordinates']
    