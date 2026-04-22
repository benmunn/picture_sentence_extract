from pathlib import Path
import json
import sys

json_input = input("Json filename: ")
data_output = input("Output text file name: ")

while not json_input:
    json_input = input("Please enter a filename or enter 'e' to exit")
    if json_input == "e":
        sys.ext(1)

if not data_output:
    data_output = "out.txt"

if json_input[-5:] != ".json":
    json_input += ".json"

if data_output[-4:] != ".txt":
    data_output += ".txt"


with open(json_input, mode="r") as f:
    json_file = f.read()

json_file = json.load(json_input)

sentences = ""
for b in json_file.get("books"):
    activities = b.get("activity")
    for activity in activities:
        if activity.get("type") == "pictureSentenceMatch":
            data = activity.get("data")
            for d in data:
                text = d.get("text")
                url = d.get("imagUrl")
                sentences += (f"Book:<{b.get("title")}>\n   Sentence: {text}\n   Url: {url}\n --------- \n")


with open(data_output, mode="w") as out:
    out.write(sentences)