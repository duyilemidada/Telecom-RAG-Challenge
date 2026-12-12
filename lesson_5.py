# Hand-made 2-number "embeddings". I picked these numbers by judgement.
# [about_mobility, about_data]
import math
""" 
Predict first (by eye, no code): which passage do you expect the arrow [0.9, 0.1] to be closest to, and which two to be furthest from?- passage three, index 2 [0.9, 0.1],​ - mostly about phone moving little about data so closest to that , least to passage 4 index 3 [0.1, 0.9]​ , 
 - so for sentence 1 [1, 0] - moving score is 1 as a lot  in common in meaning to moving , data score is 0 not related to data , for sentence two [1, 1] - is both related in meaning to moving and data then you compare two sentence by topic -  moving 1 * 1 = 1 = so both sentence overlap , while for data 1* 0 = 0 , so the two sentence dont overlap based on data then you add overlaps 1 + 0 = 1 so the two sentence are similar
 """
passage_vectors = [
    [0.8, 0.1],   # 0: AMF, registration and mobility management
    [0.1, 0.9],   # 1: SMF, PDU sessions and IP addresses
    [0.9, 0.1],   # 2: handover, phone moving between cells
    [0.1, 0.9],   # 3: UPF, forwarding data packets and internet
    [0.0, 0.6],   # 4: charging records for data sessions
]

#A. What are the top 3 for [0.1, 0.9]? Which ones tie, and what comes third? - index 1 and 3 and third is index 4,
#Change the query to [9, 1], which is ten times longer than [0.9, 0.1] but points the same way. Does the ranking change? Why, or why not? This is the reason we divide by length. - it does not affect the ranking , it scores the same just bigger volume, dividing reduce the volume so that we can compare the ratio 

# The question "How does the network keep a call going as I drive
# between towers?" is mostly about moving, so:
q_hard_vector = [0.9, 0.1]


def cosine(a, b):
  # so for dot product b and b = like  [0.8, 0.1] # so that will a list? so get item in the list and compare ?
  
  dot = 0
  sq_a = 0
  sq_b = 0
  for x, y in zip(a, b): # so q loop through list a 
    dot = dot + x * y  # so muitpling each item of list against each other 
    sq_a = sq_a + (x *x)
    sq_b =  sq_b + (y* y)

  length_a = sq_a**0.5
  length_b = sq_b**0.5
  result = dot / (length_a * length_b)
  return result

def search_vectors(query_vector, passage_vectors, k=3):
  scored = []
  for index,  passage_vector in enumerate(passage_vectors):
    s =  cosine(passage_vector, query_vector) # so passage_vector is individual list in the passage_vectors list 
    scored.append((s, index))

  scored.sort(reverse=True)

  top = scored[:k]
  indices = []

  for _, index in top:
    indices.append(index)
  return indices
  

    
#print(cosine([1, 1], [1, 0]))   # expect ~0.71
#print(cosine([1, 0], [1, 1]))   # expect ~0.71 too, but your current code gives ~0.03

print(search_vectors(q_hard_vector,passage_vectors, k=3))

#Then write two sentences: why did the arrows get q_hard right when word overlap got it wrong?  - so lets go through this so we got the score of how much they match two things in a list , we muitiple each item of two list question and passage plus dot variable value so we used that to increment so that it does not get lost across loops so dot is just muitiplying the items against each other, for sqaure we just muitiply item in same list against each other, take sqaure root , muitply the squares of two list and divide by dot value  and get result , in search vectors we then loop through list of passages and use for cosine function with question vectors 