def pack_texts(units, budget):
    current_words = 0 # so for a unit if unit size and current_word is greater than budget and unit(s) already exist in side current group , join items in current group with line breaks , append that to groups , empty current group so that we can add units in next iteration , set current words to zero, so for next if like unit size is 30 , current words is zero and budget is 100 it does to else we increase current words by unit size , append unit to current group 
    current_group = []
    groups = []
    for unit in units:
        unit_size = len(unit.split())
        
        unit_size_plus_current_words_sum  = unit_size + current_words
        if current_group and unit_size_plus_current_words_sum > budget:
            result = "\n\n".join(current_group)
            groups.append(result)
            current_group = []
            current_words = 0
        current_words = current_words + unit_size
        current_group.append(unit)
    if current_group:
        result = "\n\n".join(current_group)
        groups.append(result)
   
    return groups

def fake(n):                         # a string with exactly n words
    return " ".join(["w"] * n)

units = [fake(40), fake(70), fake(30), fake(90), fake(20)]
chunks = pack_texts(units, 100)
#print([len(c.split()) for c in chunks])   # should print [40, 100, 90, 20]

text = """i love babe , and everyone
including you """

text_list = text.splitlines()

print(text_list)