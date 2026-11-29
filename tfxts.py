# Art library created by Tellmehey
# more graphics soon.

blood = '''
  /\\ \\
 /  \\ \\
|  * | |
|    | |
 \\__/_/
'''
sword = '''
/\\
\\ \\
 \\ \\/\\
  \\/ /
  / /\\
  \\/\\/
'''

def render(art):
    if art == "blood":
        print(blood)
    elif art == "sword":
        print(sword)