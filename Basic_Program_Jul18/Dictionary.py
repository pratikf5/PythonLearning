#define a text 
def wrod_freq(text):
    #break down into list 
    splittedText = text.split()
    print (splittedText)
    counts = {}
    for word in splittedText:
        counts[word] = counts.get(word , 0) + 1
    return counts

print (wrod_freq("My name is rahul , and created rahul "))
    