def c_words():
    f = open("STORY.TXT", "r")
    text = f.read()
    upper = lower = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
    print("Uppercase:", upper)
    print("Lowercase:", lower)
    f.close()
c_words()
