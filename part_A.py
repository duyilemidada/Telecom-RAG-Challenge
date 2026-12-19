# Q1
a = [1, 2, 3]
b = a # so b value now is the list 
b.append(4) 
print(a) # remains unchanged we appended to variable b not a 

# Q2
def f(x, acc=[]):
    acc.append(x)
    return acc
print(f(1)) # becomes acc = [1]
print(f(2)) # acc = [2]

# Q3
words = ["telco", "rag", "handover", "amf", "gnb"]
print({w: len(w) for w in words if len(w) > 3}) # we loop through the list if item - letters in the item is greater than 
# q4 - sorry confused by the question , maybe test with different one 
#q5 - no clue
#q6 dont know  cosine similarity , [1, 0] with [2, 0] - different number but same structure , [1, 0] with [0, 1] - different stucture 
# q7 embedding is like adding similar things together in like alist , like similar words    

#Q8 - is generaliztion , when a model is learns the rules of training like 30 dollars above is fraud instead of patterns like high amount with other features are contributors , so it just memorizes the rules on training even it sees different situation in production it fails 
#q9 - no in like fraud since none fraud are many like 98 percent if a model says none fraud through our it will be very accurate but wrong 

#q10 - pasting data that are too large will affect performance of the LLM because it will struggle to find whats relevant to the context and be overwhelm with potential useless information , RAG gives LLM only relevant info , it groups word that are similar in meaning to the LLM

#Q11 - i dont undertand 95 percent i used ai to build it , thats one of the reason i want to learn now,




x = [1, 2, 3] 
y = x  # so just a new sticky note pointing to the list 
y = y + [4]       # note: + builds a NEW list; it is not .append,  so y still reference the list so y now reference a new list not the original list 
print(x)
print(y) # so merges the list with [4] - list  , or y just becomes [4], [1, 2, 3, 4] or [1, 2, 3] [4]

#b - + builds a new list  so its differnt from the original list being referenced s its different then when orignal list is adjusted 

# C -[3, 0] vs [1, 0] they both point right thats 1,[1, 1] vs [1, 0] - second point right , the first i dont know - dont know why you say they are up or right but they dont look like they point in same direction so thats -1 or 0


def split_into_chunks(items: list, size= 4, overlap= 1):
   chunks = []
   if overlap >= size:# so if the size of the chunk is less than  its suppose overlap so if the chunk is less than 1 
       raise ValueError("overlap must be smaller than size")
   # so jump buy step which is 3 , get the numbers that makes size 4 and dump into piece
   else:
      step = size - overlap
      for i in range(0, len(items), step): 
          piece = items[i:i + size] # so its [1,2,3,4] jump by 3 [4,5,6,7] now 4 overlap 
         

          chunks.append(piece)
          if i + size >= len(items): # if the item and 4 others is less than entire list 
              break
      return chunks 

#Your mental model of "i believe i can fly" becoming ["i", "believe", "i", "can", "fly"] is exact! Here is how size=4, overlap=1 (step = 3) actually slices that list:
#• Loop 1 (i = 0): Grabs items[0:4] -> ["i", "believe", "i", "can"] (4 words)
#• Loop 2 (i = 3): Jumps forward by step = 3, so it starts at index 3 ("can") and grabs items[3:7] -> ["can", "fly"] (Notice "can" repeated—that's the 1-word overlap!)