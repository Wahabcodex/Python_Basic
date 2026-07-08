f = open("poem.txt", "r")
content = f.read()
if("Twinkle" in content):
    print("The poem contains the word 'Twinkle'.")

else:
    print("The poem does not contain the word 'Twinkle'.")    
f.close()
