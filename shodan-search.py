import json
import shodan
import numpy as np
import csv
import argparse
import os
import time


# Configuration
API_KEY = "k9mYlWVqcdPsghnr2w29CQJL77oQrXhi"
api = shodan.Shodan(API_KEY)


def shodan_search(_query, _page=1, _sleep=0.5):
    # with open("response_{}.json".format(page)) as f:
    #     response = json.load(f)
    time.sleep(_sleep)
    try:
        print(_query, _page)
        response = api.search(query=_query, page=_page)
        matches = response["matches"]
        total = response["total"]
    except Exception as err:
        print(str(err))
        matches = []
        total = 0

    return matches, total


if __name__ == "__main__":
    # parameter
    parser = argparse.ArgumentParser()
    parser.add_argument("-i", "--input-path",
                        help="domains input path. eg: python shodan-search_mul_query.py -i shodan_query.txt", required=True)
    parser.add_argument("-o", "--output-dir",
                        help="echo the string you use here", default="Output-ShodanSearch")
    parser.add_argument("-f", "--is-single-file",
                        help="echo the string you use here", default=1)
    parser.add_argument("-m", "--min-page",
                        help="echo the string you use here", default=1)
    parser.add_argument("-M", "--max-page",
                        help="echo the string you use here", default=-1)
    args = parser.parse_args()

    # saved_data
    saved_data = []
    input_path = args.input_path
    output_dir = args.output_dir
    is_single_file = int(args.is_single_file) == 1
    min_page = int(args.min_page)
    max_page = int(args.max_page)

    if not os.path.exists(output_dir):
        os.mkdir(output_dir)

    with open(input_path) as f:
        queries = f.read().split("\n")
    while '' in queries:
        queries.remove('')

    index = 0
    begin = time.time()
    done_count = 0
    for query in queries:
        print("### QUERY: {} ###".format(query))
        cur_min_page = min_page
        cur_max_page = max_page
        if cur_max_page < 0:
            for idx in range(5):
                try:
                    matches, total = shodan_search(query, _page=min_page)
                    break
                except Exception as e:
                    print("Error:", str(e))
                    continue

            print("Number ip can get:", total)
            cur_max_page = int(np.ceil(total/100))
            saved_data += matches
            if total == 0:
                print("Query failed. Exit")
                continue

        obj_name = query.replace(":", "-").replace(" ", "-").replace('"', "")
        done_pages = [int(name.replace(obj_name + "_", "").replace(".json", ""))
                      for name in os.listdir(output_dir) if obj_name in name]
        pages = [p for p in range(min(2, cur_min_page), cur_max_page)
                 if p not in done_pages]

        # saved_data
        p = 1
        if not is_single_file:
            saved_path = '{}/{}_{}.json'.format(
                output_dir, int(time.time()), p)
            with open(saved_path, 'w') as output_file:
                output_file.write(json.dumps(saved_data))
            saved_data = []

        # while True:
        for p in pages:
            # p += 1
            for __ in range(3):
                try:
                    matches, total = shodan_search(query, _page=p)
                    saved_data += matches
                    break
                except Exception as e:
                    print("Error:", str(e))
                    continue
            done_count += 1
            remain_seconds = int((time.time()-begin) *
                                 (len(pages)-done_count)/done_count)

            print("Page {}. IP Number: {}. Remain time: {}"
                  .format(
                      p,
                      len(saved_data),
                      time.strftime('%Hh%Mm%Ss', time.gmtime(remain_seconds))
                  ))
            if not is_single_file and len(saved_data) > 0:
                saved_path = '{}/{}_{}.json'.format(
                    output_dir, obj_name, p)
                with open(saved_path, 'w') as output_file:
                    output_file.write(json.dumps(saved_data))
                saved_data = []

    # saved_data = list(set(saved_data))
    # print("After filter. Total ip:", len(saved_data))
    if (is_single_file):
        saved_path = '{}/{}_{}.json'.format(
            output_dir, obj_name.replace("/", "_").replace(":", "_"), time.strftime("%Y%m%d-%H%M%S"))
        with open(saved_path, 'w') as output_file:
            output_file.write(json.dumps(saved_data))

    print("DONE ^_^. Saved file in path:", saved_path)
