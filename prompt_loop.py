#using_post.py

import requests
import json
import io
import os
import time

##===== 1. Get the initial prompt
initial = str(input("Enter initial prompt:  "))

##===== 2. define the query
#os.system("ollama list")
print("defining query")

url = "http://localhost:11434/api/generate"

headers = {"Content-Type": "application/json"}

data = {
    "model": "deepseek-r1",
    "system": "I want to prompt you for data extraction. Improve my prompt, add in additional points which may help you execute the task. Output just your improved prompt. No addition notes, no additional options, no comments nor thoughts. ",
    "prompt": initial,
    "stream": False}

#===# 3. Send the initial query using post protocol #====#
print("Query has been sent. Waiting for LLM...")
start = time.time()
response = requests.post(url, headers=headers, data=json.dumps(data))
print("Time usage: ", time.time()-start)


#===# 4. Format the output into a readable thing
print("received response, formatting... ")
ans = ""

lines = str(response.text).split("\n")
for l in lines:
    try:
        response_dict = json.loads(l)
        ans += response_dict["response"]

    except Exception as e:
        print(e)

#strip the thought process:
index = ans.find("</think>")
improved_prompt = ans[index+8:-1]
thought_process = ans[0:index+8]


print(thought_process)
print("-------------------------------------")
print(improved_prompt)


print("================================================================")
#=== 5. Compare the new prompt the the old one (Benchmarking)


data = {
    "model": "deepseek-r1",
    "system": "I will feed you two prompts which asks you to do the same task. Choose the better prompt and output it exactly as it is. Consider clarity, precision and whether you understand it.",
    "prompt": "Prompt 1: '" + initial + "'   Prompt 2: " + improved_prompt,
    "stream": False}

#===# 3. Send the initial query using post protocol #====#
print("Query has been sent. Waiting for LLM...")
start = time.time()
response = requests.post(url, headers=headers, data=json.dumps(data))
print("Time usage: ", time.time()-start)


#===# 4. Format the output into a readable thing
print("received response, formatting... ")
ans = ""

lines = str(response.text).split("\n")
for l in lines:
    try:
        response_dict = json.loads(l)
        ans += response_dict["response"]

    except Exception as e:
        print(e)

#strip the thought process:
index = ans.find("</think>")
improved_prompt = ans[index+8:-1]
thought_process = ans[0:index+8]

print(thought_process)
print("-------------------------------------")
print(improved_prompt)


print("================================================================")
