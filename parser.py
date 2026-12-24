import sys

filename = sys.argv[1]

print()

with open(filename) as f:

    repeats = {}

    for line in f:
        if 'Failed password' in line:
           words = line.split()
           index = words.index('from')
           ip = words[index + 1]
           repeats[ip] = repeats.get(ip,0) + 1

    ranked = sorted(repeats.items(),key=lambda pair: pair[1],reverse = True)

    for ip, repeat in ranked:
        if repeat >= 5:
            flag =  '<--! POSSIBLE BRUTE FORCE !-->'
        else:
            flag = ''
        print(f"{ip}: {repeat} Failed Attempts {flag}")

print()
    
