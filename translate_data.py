import json
import os
import glob
import time
from deep_translator import GoogleTranslator

def translate_files():
    translator = GoogleTranslator(source='auto', target='bn')
    data_dir = os.path.join("src", "data")
    
    files_to_translate = glob.glob(os.path.join(data_dir, "*.json"))
    
    for filepath in files_to_translate:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        print(f"Translating {filepath}...")
        
        def process_item(item):
            keys_to_translate = ["name", "summary", "description", "label", "text", "note", "area", "type", "bestTimeToVisit", "idealDuration"]
            
            for key in keys_to_translate:
                if key in item and isinstance(item[key], str) and item[key]:
                    if f"{key}Bn" not in item:
                        try:
                            res = translator.translate(item[key])
                            time.sleep(0.01)
                            item[f"{key}Bn"] = res
                        except Exception as e:
                            print(f"Failed {item[key]}: {e}")
                        
            array_keys = ["categories", "goodFor", "topAttractions", "tags"]
            for key in array_keys:
                if key in item and isinstance(item[key], list):
                    if f"{key}Bn" not in item:
                        item[f"{key}Bn"] = []
                        for val in item[key]:
                            try:
                                res = translator.translate(val)
                                time.sleep(0.01)
                                item[f"{key}Bn"].append(res)
                            except Exception as e:
                                print(f"Failed list val {val}: {e}")
                                item[f"{key}Bn"].append(val)
                            
        def walk(obj):
            if isinstance(obj, list):
                for item in obj:
                    walk(item)
            elif isinstance(obj, dict):
                process_item(obj)
                for k, v in obj.items():
                    if isinstance(v, (dict, list)):
                        walk(v)
                        
        walk(data)
        
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
    print("Done!")

if __name__ == "__main__":
    translate_files()
