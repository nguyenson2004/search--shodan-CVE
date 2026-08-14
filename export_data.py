import sys
import json
import os

if __name__ == "__main__":
    # params
    args = sys.argv
    if len(args) < 3:
        print('python export_data.py <input-dir> <output-path>')
        exit()
    input_dir = args[1]
    output_path = args[2]

    # process
    names = os.listdir(input_dir)
    lines = ["ip,host,port,hostnames,org,country"]
    for name in names:
        path = os.path.join(input_dir, name)
        with open(path, encoding='utf8') as f:
            json_data = json.load(f)
        for obj_data in json_data:
            try:
                if obj_data["org"] == None:
                    obj_data["org"] = ""
                if 'http' not in obj_data:
                    obj_data["http"] = {"host": obj_data["ip_str"]}
                line = ",".join([
                    obj_data["ip_str"],
                    obj_data["http"]["host"],
                    str(obj_data["port"]),
                    ";".join(obj_data["hostnames"]),
                    obj_data["org"].replace(',', ""),
                    obj_data["location"]["country_name"].replace(",", ".")
                ])
                lines.append(line)
            except:
                print(obj_data)
                exit()
    
    # saved
    with open(output_path, 'w', encoding='utf8') as f:
        f.write("\n".join(lines))
    print(f"Saved in {output_path}")